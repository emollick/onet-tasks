# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SOP-07\_12S\_library\_refresh\_rev4.docx

[Open the file](inputs/SOP-07_12S_library_refresh_rev4.docx) · Word document, 39 KB

Thread Creek Environmental Genetics, Flint, MI. SOP-07, rev. 4, 2026-01-12. Owner: B. Fernandez

The library holds one trimmed 12S barcode (the MiFish-U insert) per species per haplotype for the fishes on our Michigan checklist. The pipeline assigns every eDNA read against it, so a wrong label here becomes a wrong species in a client report.

#### 1. Names

The checklist workbook is the authority. Accepted names go in taxon.scientific_name, and genus, family and common name follow the checklist. When a name changes, update the taxon row in place (same taxon_id) and put the old name in the synonym table. Species new to the list get the next taxon_id, in checklist order.

GenBank and field names are matched to the checklist through the accepted names and “other names seen”.

#### 2. Rows already in the library

Check every GenBank accession we hold against the status file. Rows are never deleted and ref_ids are never reused.

- **New version, same insert:** update the accession on the row.

- **New version, different insert:** retire the old row and treat the new version as a new record.

- **Suppressed:** if the row has a live accession in ref_support, that accession moves up onto the row (with its voucher and locality), comes out of ref_support, and the row stays active under the same ref_id. If it has several, choose as in section 5. If it has none, retire the row.

#### 3. What can go in

The standing GenBank query is broad and overlaps the previous quarter, so a good part of each pull is not for us. Our own vouchers go through the same checks. Records that are not loaded go in the change log with one of these codes:

| **Code**     | **Use for**                                                     |
|--------------|-----------------------------------------------------------------|
| DUP_ACC      | This accession and version is already in ref_seq or ref_support |
| OUT_OF_SCOPE | Species not on the checklist                                    |
| NOT_SPECIES  | sp., cf., aff. and hybrids                                      |
| ENV          | Environmental sample, no specimen behind it                     |
| UNVERIFIED   | GenBank marks the record UNVERIFIED                             |
| NO_COVERAGE  | Does not span the whole insert                                  |
| AMBIG        | Any base other than A, C, G, T inside the insert                |

#### 4. Trimming

The insert is everything between the MiFish-U primers, primers removed, upper case, in the direction of the forward primer. Allow up to 3 mismatches in each primer.

Forward GTCGGTAAAACTCGTGCCAGC  
Reverse CATAGTGGGGTATCTAATCCCAGTTTG

Many barcode deposits have had one or both primers stripped already. They are fine as long as the insert is complete end to end; check against a relative in the library. Deposits on the opposite strand are fine once turned round.

#### 5. Haplotypes

One active row per species per distinct insert, exact match. If a new record matches an insert we already have for that species, add its accession to ref_support for that row. If several new records share a new insert, one becomes the row and the rest go in ref_support. Preference: our own voucher, then GenBank with a specimen voucher, then GenBank without; lowest accession breaks a tie.

Two species with the same insert is a fact about the marker, not an error. Keep both rows.

#### 6. Placement

Compare every new insert with the active rows before it goes live. Its nearest match should be in its own genus. For a genus we do not hold yet, the nearest match should be in the right family; for a family we do not hold yet, nothing should match at 97% or better. Anything that fails is loaded with status hold and a note saying what it matched. Julie decides on holds.

#### 7. Tables

New ref_ids continue the TC12S series, in order of accepted species name, then accession. Holds are numbered in the same run.

| **Table**   | **Notes**                                                                                                                                                             |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| taxon       | One row per checklist species. updated_release is the last release that changed the row.                                                                              |
| synonym     | Old or alternative name to taxon_id.                                                                                                                                  |
| ref_seq     | status is active, hold or retired. A retired row gets retired_release and a note. For our vouchers the accession and the specimen voucher are both the TCEG-F number. |
| ref_support | Other accessions with the same species and insert as a row.                                                                                                           |
| release     | One row per release. n_active is active rows; n_taxa is species with at least one active row. prepared_by is the initials of whoever ran it.                          |
| changelog   | One line per action. rename and new_taxon carry the taxon_id; everything else carries the ref_id too.                                                                 |

changelog actions: add, hold, clear (hold made active), support, version (accession updated on the row), replace (old row retired for a new version), promote (support accession moved up), retire, rename, new_taxon.

#### 8. What goes out

- **tceg_12S\_\<release\>.sqlite**: last release’s database, updated. Keep the schema as it is.

- **tceg_12S\_\<release\>.fasta**: active rows only, in ref_id order, sequence on one line, same SINTAX header as the last release.

- **tceg_12S\_\<release\>\_changelog.xlsx**, with these tabs:

| **Tab**       | **Contents**                                                                                                |
|---------------|-------------------------------------------------------------------------------------------------------------|
| Summary       | Active rows, species covered, last release against this one; count of each action; not-loaded count by code |
| Added         | New rows, with ref_id, species, accession, voucher, insert length                                           |
| Support       | Accessions added to ref_support and the row they support                                                    |
| Existing rows | Versions, replacements, promotions, retirements, holds cleared                                              |
| Names         | Renames and new species                                                                                     |
| Holds         | Rows on hold, what they are labelled, what they matched and at what identity                                |
| Not loaded    | Accession, name as deposited, code                                                                          |
| Gaps          | Checklist species with no active row, and anything in this pull that nearly helped                          |
| Shared        | Groups of species that have an identical insert, with the ref_ids                                           |

## accession\_status\_2026-07-13.tsv

[Open the file](inputs/accession_status_2026-07-13.tsv) · table, 17 KB

| query\_accession | current\_accession | status | update\_date | comment |
|---|---|---|---|---|
| KY310010.1 | KY310010.1 | live | 22-FEB-2018 |   |
| KY356113.1 | KY356113.1 | live | 25-APR-2020 |   |
| KY360472.1 | KY360472.1 | live | 27-SEP-2018 |   |
| KY367131.2 | KY367131.2 | live | 10-JAN-2023 |   |
| KY420665.1 | KY420665.1 | live | 14-SEP-2018 |   |
| KY436543.2 | KY436543.2 | live | 14-JUL-2020 |   |
| KY441200.1 | KY441200.1 | live | 05-JUL-2021 |   |
| KY499416.1 | KY499416.1 | live | 13-DEC-2024 |   |
| KY660949.1 | KY660949.2 | live | 06-JUN-2026 |   |
| KY679252.1 | KY679252.1 | live | 16-JUL-2018 |   |
| KY688127.2 | KY688127.2 | live | 22-JUL-2025 |   |
| KY707401.2 | KY707401.2 | live | 08-MAY-2019 |   |
| KY802588.1 | KY802588.1 | live | 19-MAY-2025 |   |
| KY812695.1 | KY812695.1 | live | 24-AUG-2025 |   |
| KY816377.1 | KY816377.1 | live | 01-MAR-2024 |   |
| KY838178.2 | KY838178.2 | live | 06-SEP-2024 |   |
| KY901306.1 | KY901306.1 | suppressed | 09-JUN-2026 | Record removed at submitter request |
| KY914667.2 | KY914667.2 | live | 20-FEB-2020 |   |
| KY921677.1 | KY921677.1 | live | 24-JUL-2018 |   |
| KY922821.1 | KY922821.1 | live | 21-MAY-2019 |   |
| KY945203.1 | KY945203.1 | live | 25-FEB-2023 |   |
| MG119315.1 | MG119315.1 | live | 13-DEC-2020 |   |
| MG121465.2 | MG121465.2 | live | 24-OCT-2018 |   |
| MG149591.2 | MG149591.2 | live | 17-OCT-2022 |   |
| MG158444.1 | MG158444.1 | live | 15-AUG-2025 |   |
| MG187287.1 | MG187287.1 | live | 16-MAY-2019 |   |
| MG263270.1 | MG263270.1 | live | 05-NOV-2023 |   |
| MG266640.1 | MG266640.1 | live | 14-JAN-2022 |   |
| MG312163.1 | MG312163.1 | live | 07-FEB-2019 |   |
| MG421081.1 | MG421081.1 | live | 22-JUN-2018 |   |
| MG421809.1 | MG421809.1 | live | 17-SEP-2019 |   |
| MG454218.1 | MG454218.1 | live | 20-NOV-2025 |   |
| MG466466.1 | MG466466.1 | live | 26-MAY-2021 |   |
| MG467079.1 | MG467079.1 | live | 12-MAY-2021 |   |
| MG484222.2 | MG484222.2 | live | 10-APR-2021 |   |
| MG487725.1 | MG487725.1 | live | 22-MAR-2023 |   |
| MG488583.1 | MG488583.1 | live | 22-DEC-2023 |   |
| MG502365.1 | MG502365.1 | live | 28-JAN-2018 |   |
| MG555403.1 | MG555403.1 | live | 21-DEC-2021 |   |
| MG556481.1 | MG556481.1 | live | 07-OCT-2018 |   |
| MG571007.1 | MG571007.1 | live | 21-APR-2018 |   |
| MG574338.1 | MG574338.1 | live | 21-MAR-2022 |   |
| MG595781.1 | MG595781.1 | live | 24-MAY-2025 |   |
| MG614644.1 | MG614644.1 | live | 04-JAN-2018 |   |
| MG627036.1 | MG627036.1 | live | 26-JAN-2018 |   |
| MG628611.1 | MG628611.1 | live | 15-NOV-2018 |   |
| MG644327.1 | MG644327.1 | live | 04-DEC-2020 |   |
| MG679380.1 | MG679380.1 | live | 21-AUG-2018 |   |
| MG725521.1 | MG725521.1 | live | 23-NOV-2024 |   |
| MG757956.1 | MG757956.1 | live | 12-APR-2018 |   |
| MG778243.2 | MG778243.2 | live | 14-AUG-2019 |   |
| MG806637.1 | MG806637.1 | live | 15-OCT-2024 |   |
| MG826230.1 | MG826230.1 | live | 05-AUG-2025 |   |
| MG856200.1 | MG856200.1 | live | 23-MAY-2024 |   |
| MG873415.1 | MG873415.1 | live | 27-FEB-2022 |   |
| MG879611.1 | MG879611.1 | live | 11-APR-2025 |   |
| MG889263.1 | MG889263.1 | live | 04-OCT-2022 |   |
| MG926231.1 | MG926231.1 | live | 22-AUG-2022 |   |
| MG965382.1 | MG965382.1 | live | 11-SEP-2024 |   |

… (359 more rows in the original file)

## genbank\_12S\_pull\_2026-07-13.gb

[Open the file](inputs/genbank_12S_pull_2026-07-13.gb) · GB file, 302 KB

```
LOCUS       KY660949                 836 bp    DNA     linear   VRT 06-JUN-2026
DEFINITION  Esox lucius isolate B324 12S ribosomal RNA gene, partial sequence;
            mitochondrial.
ACCESSION   KY660949
VERSION     KY660949.2
KEYWORDS    .
SOURCE      mitochondrion Esox lucius (northern pike)
  ORGANISM  Esox lucius
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Esociformes; Esocidae;
            Esox.
REFERENCE   1  (bases 1 to 836)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Mitochondrial 12S reference sequences for fishes of the Upper
            Midwest
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 836)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Direct Submission
  JOURNAL   Submitted (01-SEP-2017) Upper Midwest Fish Barcode Initiative
COMMENT     On Jun 6, 2026 this sequence version replaced KY660949.1.
            ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..836
                     /organism="Esox lucius"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="B324"
                     /geo_loc_name="USA: Ohio, Maumee River"
                     /collection_date="18-May-2016"
                     /tissue_type="muscle"
     rRNA            <1..>836
                     /product="12S ribosomal RNA"
ORIGIN
        1 ggcttggtcc tgactttact accagcttta acccgactta cacacgcaag tctccgcacc
       61 cctgtgaaaa taccctcaat cccctgctcg gggacgagga acaggtatca ggcacacacc
      121 tgtagcccaa gacgtctagt caagtcacgc ccccggggaa attcagcagt gatggatatt
      181 gagccataaa tgaaaacttg acttagtgaa ggttaaagag ggtcggtaaa actcgtgcca
      241 gccaccgcgg ttatacgaga gactcaagtt attaatcacc ggcgtaaagg gtggttaaga
      301 aacacccatt aaccaaaacc aaacacctcc caggctgtta tacgcttccg gaagtctgaa
      361 gcccaaacac gaaagtggat ttattatatc tgacctcacg aaagctacga tacaaactgg
      421 gattagatac cccactatgc ctagccctaa acattgatag aatattacac ttactatccg
      481 cccgggtgtt acgagcatta gcttaagacc caaaggactt ggtggtactt tagacctccc
      541 taaaggagcc tgttctataa ccgataattc ccgttagacc tcacccttcc ttgtttttcc
      601 cgcctataca tcgccgtcat cagcttaccc tgtaaaggtc taatagtgag cagagttggc
      661 acagcccaga acgtcaggtc gaggtgtagc gcatggagag ggtagaaatg ggctacgttt
      721 tctaagacag taaacacgag cggtgtcctg aaaagtgcat tcaaaggtgg atctagcaat
      781 aagtaggaaa tagagtgtcc cgctgaatcc ggccctggag cgcgcacaca tcgccc
//

LOCUS       PV173472                 841 bp    DNA     linear   VRT 09-APR-2026
DEFINITION  Pimephales promelas isolate G972 12S ribosomal RNA gene, partial
            sequence; mitochondrial.
ACCESSION   PV173472
VERSION     PV173472.2
KEYWORDS    .
SOURCE      mitochondrion Pimephales promelas (fathead minnow)
  ORGANISM  Pimephales promelas
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Cypriniformes; Leuciscidae;
            Pimephales.
REFERENCE   1  (bases 1 to 841)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Mitochondrial 12S reference sequences for fishes of the Upper
            Midwest
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 841)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Direct Submission
  JOURNAL   Submitted (03-OCT-2025) Upper Midwest Fish Barcode Initiative
COMMENT     On Apr 9, 2026 this sequence version replaced PV173472.1.
            ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..841
                     /organism="Pimephales promelas"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="G972"
                     /specimen_voucher="LENF:Fish:15083"
                     /geo_loc_name="Canada: Ontario, Lake Erie"
                     /collection_date="23-Jan-2025"
     rRNA            <1..>841
                     /product="12S ribosomal RNA"
ORIGIN
        1 ggcttggtcc tgactttact atcagtttta gcccaactta cacatgcaag tcttcgcacc
       61 cctgtgagaa tgccttcaat cccctgcccg aggacgagga gaaggtatca ggcacgcacc
      121 tgtagtccaa gacgcctagc caaaccacac ccccagggta atccagcaga gatacctatt
      181 aagtcataag tgaagacttg acttagttaa ggttaaagag ggtcggtaaa actcgtgcca
      241 gccaccgcgg ttatacgaga ggtcctagtt gattgtatag cggcgtaaag ggtggttaac
      301 aataaatact aaaataaagt caaacggccc cttgatcgtc atacgcttct aggcgtccga
      361 agccctaata cgaaagtagc tttaataaac cctcttgacc ccacgaaagc agagaaacaa
      421 actgggatta gataccccac tatgcctaac cctaaacatt gatacaatat tacacctact
      481 atccgcccgt gcatcacgag tattaactta agacccagaa gacttggcgg tgctttagac
      541 ccccctagag gagcctgttc taaaaccgat aatacccgtt aaacctcacc cttctttgtt
      601 ttttccgcct atataccgcc gtcgtcagct taccctgtga gggtctaata gtaagcaaga
      661 ttggtacagc ccagaatgcc gggccgaggt gtagcgtatg gggagggaag aaatgggctg
      721 cattttctaa aacagtaaat acgaacgatg tactgaagag tacatccaaa ggtggattca
      781 gcagtaagta agaaatggag tgtcccgccg aatccggccc tgaagcgtgc acacgccgcc
      841 c
//

LOCUS       PV501687                 837 bp    DNA     linear   VRT 22-APR-2026
DEFINITION  Salvelinus fontinalis isolate E602 12S ribosomal RNA gene, partial
            sequence; mitochondrial.
ACCESSION   PV501687
VERSION     PV501687.2
KEYWORDS    .
SOURCE      mitochondrion Salvelinus fontinalis (brook trout)
  ORGANISM  Salvelinus fontinalis
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Salmoniformes; Salmonidae;
            Salvelinus.
REFERENCE   1  (bases 1 to 837)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Mitochondrial 12S reference sequences for fishes of the Upper
            Midwest
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 837)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Direct Submission
  JOURNAL   Submitted (09-AUG-2025) Upper Midwest Fish Barcode Initiative
COMMENT     On Apr 22, 2026 this sequence version replaced PV501687.1.
            ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..837
                     /organism="Salvelinus fontinalis"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="E602"
                     /specimen_voucher="GLTC:Fish:1939"
                     /geo_loc_name="USA: Michigan, Grand River"
                     /collection_date="28-Jul-2023"
     rRNA            <1..>837
                     /product="12S ribosomal RNA"
ORIGIN
        1 ggcctggttc tgactttact atcaggttta acccaactta cacatgcaag tctccgcacc
       61 cctgtgagaa tgccctcgat ctcctgcccg ggaacgagga gccggcatcg ggcacacatc
      121 tgtagcccca gacgtctagt caagccacac ccccaaggga atttaacagt gacagatatt
      181 aagccgtgag tgaaaactcg acttagtcaa agttaaagaa ggtcggtaaa actcgtgcca
      241 gccaccgcgg ttatacgaga agcccaggtt gacaatcatc ggcgtaaagg gtggttaagg
      301 atagtcaact aactaaagcc gaacactttt aaaatagtta tacgcatctg taggttaaga
      361 agcatcacta cgaaagtagc tttagaacat ctgaacccac gaaagctatg gcacaaactg
      421 ggattagata ccccactatg cctagcccta aacattgata gaatattaca cttactatct
      481 gcccggatac tacgagcatt agcttaaaac ccaaaggact cggcggtgct ttagaccccg
      541 ctagagaagc ctgttctaga accaataatc cccgtttaac ctcacccctc cctattcttc
      601 ccgcctacat accactgccg tcagcttacc ctgtaaaggt ttaatagtaa gcaaaaatgg
      661 cacagcccga aacgtcagat cggggcgtag cgtatggaaa gggaagaaat gggctacatt
      721 ttctaaagca gtagatacga acgacgtact gaaaaataca tccaaaggtg gatttagcag
      781 taagtaggaa atagagtgtc ccgctgaatc cggccctgaa gcgcgtacac actgccc
//

LOCUS       PX697366                 832 bp    DNA     linear   VRT 03-JUL-2026
DEFINITION  Notropis atherinoides isolate A770 12S ribosomal RNA gene, partial
            sequence; mitochondrial.
ACCESSION   PX697366
VERSION     PX697366.1
KEYWORDS    .
SOURCE      mitochondrion Notropis atherinoides (emerald shiner)
  ORGANISM  Notropis atherinoides
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Cypriniformes; Leuciscidae;
            Notropis.
REFERENCE   1  (bases 1 to 832)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Mitochondrial 12S reference sequences for fishes of the Upper
            Midwest
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 832)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Direct Submission
  JOURNAL   Submitted (13-JUN-2026) Upper Midwest Fish Barcode Initiative
COMMENT     ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..832
                     /organism="Notropis atherinoides"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="A770"
                     /geo_loc_name="USA: Michigan, Shiawassee River"
                     /collection_date="13-Mar-2025"
                     /tissue_type="muscle"
     rRNA            <1..>832
                     /product="12S ribosomal RNA"
ORIGIN
        1 caaaggcttg gtcctgactt cactatcagt tttaacccaa cttacacatg caagtcttcg
       61 cacccctgcg agaatgcctt caatcccctg cccgaggacg aggagagggt atcaggcacg
      121 cacctgtagt ccaagacgcc tagccaaacc acacccccag ggtaatccgg cagtgatacc
      181 tattaagtca taagtgaaga cttgacttag ttaaggttaa agagggtcgg taaaactcgt
      241 gccagccacc gcggttatac gagaggccct agtcgattgt atcacggcgt aaagggaggt
      301 taaagataaa tactaaaata aagtcgaatg gcgccttggt cgtaatacgc tccttggcgt
      361 ccaaagccct aatacgaaag caactttaat agacccacct gatcccacga aagctgagaa
      421 acaaactggg attagatacc ccactatgcc taaccccaaa cattgataga atattacacc
      481 tactatccgc ccgtgcatca cgagtattaa cttaagaccc agaagacttg gcggtgcttt
      541 agacccccct agaggggcct gttctaaaac cgataatacc cgttaaacct cacccttctt
      601 tgttttttcc gcctatatac cgccgtcgtc agcttaccct gtgagagtct aatagtaagc
      661 aagattggca cagcccagaa tgtcaggccg aggtgtagcg tatggggagg gaagaaatgg
      721 gctgcatttt ctaaaacagt aaatacgaac gatgtactga agagtacatc caaaggtgga
      781 ttcagcagta agtaagaaat ggagtgtccc gccgaatccg gccctgaaac gt
//

LOCUS       PX698819                 824 bp    DNA     linear   VRT 06-MAY-2026
DEFINITION  Misgurnus anguillicaudatus isolate C614 12S ribosomal RNA gene,
            partial sequence; mitochondrial.
ACCESSION   PX698819
VERSION     PX698819.1
KEYWORDS    .
SOURCE      mitochondrion Misgurnus anguillicaudatus (oriental weatherfish)
  ORGANISM  Misgurnus anguillicaudatus
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Cypriniformes; Cobitidae;
            Misgurnus.
REFERENCE   1  (bases 1 to 824)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Mitochondrial 12S reference sequences for fishes of the Upper
            Midwest
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 824)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Direct Submission
  JOURNAL   Submitted (08-MAR-2026) Upper Midwest Fish Barcode Initiative
COMMENT     ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..824
                     /organism="Misgurnus anguillicaudatus"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="C614"
                     /specimen_voucher="UMFB:Fish:2601"
                     /geo_loc_name="Canada: Ontario, Lake Huron"
                     /collection_date="16-May-2024"
                     /tissue_type="muscle"
     rRNA            <1..>824
                     /product="12S ribosomal RNA"
ORIGIN
        1 cttggttctg actttactat cagctttaac ccaactttca catgtaagtc cccgcatccc
       61 tgcgaggctg ccctcaatcc cttgcccggg gacgaggagc aggcgtcagg cacacacctg
      121 tagcccaaga tgtcgagcca agctataccc ccaagggaat ccagcaacga tagatattaa
      181 accataagtg aaaacttgac ttagttaaag ttaaagaggg tcggtaaaac tcgtgccagc
      241 caccgcggtt atacgagagg cctaagatga tagtatagcg gcgtaaagcg gtgtttaaag
      301 atggcgaaga taaagtcgaa tggcccgcta ggctatcata cgcttttgga tgtccgaagc
      361 ccgacgcacg aaagcagctt taagagggct taaactggcc ccacgaaagc tgggaaacaa
      421 actgggatta gataccccac tatgcccatc cttagacatt gatagaatat tgcacttact
      481 atccgcccgg gtactacgag cattagctta gaacccaaag gacttggcgg tactttgggc
      541 ccccctagag gagcctgttc tagaaccgat aatccccgtt aaacctcacc cttccttgtt
      601 ttttccgctt atgtaccgcc gtcgtcagcc taccctgtga aggtctaata ataagcaaaa
      661 tcggcacagt ccagaacgtc aggccgaggt gtagcgtctg gagaggaaaa aaatgggcta
      721 cattttatga aacagtaaag acggacgatg tactgaaaag tacatccaaa ggtggattta
      781 gcagtaatta ggaaatagag tgtcctactg aatccggctc tgaa
//

LOCUS       PX528036                 169 bp    DNA     linear   VRT 29-MAY-2026
DEFINITION  Sander canadensis isolate E358 12S ribosomal RNA gene, partial
            sequence; mitochondrial.
ACCESSION   PX528036
VERSION     PX528036.1
KEYWORDS    .
SOURCE      mitochondrion Sander canadensis (sauger)
  ORGANISM  Sander canadensis
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Perciformes; Percidae;
            Sander.
REFERENCE   1  (bases 1 to 169)
  CONSRTM   Lake Erie Nearshore Fish Reference Project
  TITLE     MiFish reference barcodes from vouchered Great Lakes fishes
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 169)
  CONSRTM   Lake Erie Nearshore Fish Reference Project
  TITLE     Direct Submission
  JOURNAL   Submitted (13-APR-2026) Lake Erie Nearshore Fish Reference Project
FEATURES             Location/Qualifiers
     source          1..169
                     /organism="Sander canadensis"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="E358"
                     /geo_loc_name="USA: Illinois, Fox River"
                     /collection_date="22-Nov-2023"
                     /tissue_type="fin clip"
     rRNA            <1..>169
                     /product="12S ribosomal RNA"
ORIGIN
        1 caccgcggtt atacgagagg cccaagttgg cagacaccgg cgtaaagagt ggttagggga
       61 atataaaact agagccgaac gctctcaagg ctgttatacg cactcgaagg cgagaagcct
      121 taatacgaaa gtagctttat tctatcccaa ctccacgaaa gctgcgata
//

LOCUS       PX515874                 376 bp    DNA     linear   VRT 09-MAY-2026
DEFINITION  Pylodictis olivaris isolate C933 12S ribosomal RNA gene, partial
            sequence; mitochondrial.
ACCESSION   PX515874
VERSION     PX515874.1
KEYWORDS    .
SOURCE      mitochondrion Pylodictis olivaris (flathead catfish)
  ORGANISM  Pylodictis olivaris
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Siluriformes; Ictaluridae;
            Pylodictis.
REFERENCE   1  (bases 1 to 376)
  CONSRTM   Midcontinent Fish Systematics Group
  TITLE     12S rRNA variation in small-bodied fishes
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 376)
  CONSRTM   Midcontinent Fish Systematics Group
  TITLE     Direct Submission
  JOURNAL   Submitted (15-APR-2026) Midcontinent Fish Systematics Group
COMMENT     ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..376
                     /organism="Pylodictis olivaris"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="C933"
                     /specimen_voucher="UMFB:Fish:25686"
                     /geo_loc_name="USA: Wisconsin, Wolf River"
                     /collection_date="13-Mar-2024"
                     /tissue_type="fin clip"
     rRNA            <1..>376
                     /product="12S ribosomal RNA"
ORIGIN
        1 aaactgggat tagatacccc actatgccca gccctaaacg ttgatggaat attacacttg
       61 ccatctgccc ggatattacg agcattagct taaaacccaa aggacttggc ggtactttag
      121 accctcctag aggaacctgt tctagggccg ataatccctg ttaaacttca ctcttccttg
      181 tttttcccgc ctatataccg ccgctgtcag ctcaccctgt gaaggtctat tagtaagtaa
      241 gattggcaca gcccagaacg tcaggtcgag atgtagtgta tggagaggga agaaatggga
      301 tacattttct aaaacagtaa atacgagcga tgtactgaaa aatacatcca gaggtggatt
      361 tagcagcaag taggaa
//

LOCUS       PX885916                 831 bp    DNA     linear   VRT 02-JUN-2026
DEFINITION  Pylodictis olivaris isolate H612 12S ribosomal RNA gene, partial
            sequence; mitochondrial.
ACCESSION   PX885916
VERSION     PX885916.1
KEYWORDS    .
SOURCE      mitochondrion Pylodictis olivaris (flathead catfish)
  ORGANISM  Pylodictis olivaris
            Eukaryota; Metazoa; Chordata; Craniata; Vertebrata; Euteleostomi;
            Actinopterygii; Neopterygii; Teleostei; Siluriformes; Ictaluridae;
            Pylodictis.
REFERENCE   1  (bases 1 to 831)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Mitochondrial 12S reference sequences for fishes of the Upper
            Midwest
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 831)
  CONSRTM   Upper Midwest Fish Barcode Initiative
  TITLE     Direct Submission
  JOURNAL   Submitted (22-JAN-2026) Upper Midwest Fish Barcode Initiative
COMMENT     ##Assembly-Data-START##
            Sequencing Technology :: Sanger dideoxy sequencing
            ##Assembly-Data-END##
FEATURES             Location/Qualifiers
     source          1..831
                     /organism="Pylodictis olivaris"
                     /organelle="mitochondrion"
                     /mol_type="genomic DNA"
                     /isolate="H612"
                     /geo_loc_name="USA: Michigan, Au Sable River"
                     /collection_date="22-Jul-2025"
                     /tissue_type="muscle"
     rRNA            <1..>831
                     /product="12S ribosomal RNA"
ORIGIN
        1 caaagacttg gacctgactc tactatcagc tttaacccaa cttacacatg caagtttccg
       61 cacccctgtg agaatgccct caaactcctg cccgagggcg aggagcaggc gccaggcaca
      121 cacttgtgac ccaagacgcg cagccaagcc acatccccaa gggaattcaa cagtggtaga
      181 tattaagcca taagtgaaaa cttgacttag ttgaagttaa agagggccgg taaaactcgt
      241 gccagccacc gcggttatac gaaaggctct agttgatggc cacggcgtaa agggtggtta
      301 aggacaatat aaaaataaag cctaacggcc cctgggccac tatacgcgcc cggagatccg
      361 aagcccaatc acgaaagcag ctttattata ccctgtctcc atgaaaactg agacacaaac
      421 tgggattaga taccccacta tgcccagccc taaacgttga tggaatatta cacttgccat
      481 ctgcccggat attacgagca ttagcttaaa acccaaagga cttggcggta ctttagaccc
      541 tcctagagga acctgttcta gggccgataa tccctgttaa acttcactct tccttgtttt
      601 tcccgcctat ataccgccgc tgtcagctca ccctgtgaag gtctattagt aagtaagatt
      661 ggcacagccc agaacgtcag gtcgagatgt agtgtatgga gagggaagaa atgggataca
      721 ttttctaaaa cagtaaatac gagcgatgta ctgaaaaata catccagagg tggatttagc
      781 agcaagtagg aaatagagta tcccgctgaa accggccctg aagcgcgcac a
//

LOCUS       PX818329                 171 bp    DNA     linear   VRT 11-JUL-2026
DEFINITION  Salmo salar isolate H131 12S ribosomal RNA gene, partial sequence;
            mitochondrial.
ACCESSION   PX818329
VERSION     PX818329.1
KEYWORDS    .
SOURCE      mitochondrion Salmo salar (atlantic salmon)
  ORGANISM  Salmo salar

… (the rest is in the original file)
```

## michigan\_fish\_checklist\_2026-06-22.xlsx

[Open the file](inputs/michigan_fish_checklist_2026-06-22.xlsx) · Excel workbook, 14 KB

**Sheet: Checklist**

| TCEG Michigan fish checklist, rev. 2026-06-22 (J. Tanaka). 152 species. Accepted names in column D are the names we report. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Class | Order | Family | Accepted name | Common name | Status | Other names seen (GenBank, older keys) | Rev. 2026 |
| Hyperoartia | Petromyzontiformes | Petromyzontidae | Ichthyomyzon castaneus | Chestnut lamprey | Native |   |   |
| Hyperoartia | Petromyzontiformes | Petromyzontidae | Ichthyomyzon fossor | Northern brook lamprey | Native |   |   |
| Hyperoartia | Petromyzontiformes | Petromyzontidae | Ichthyomyzon unicuspis | Silver lamprey | Native |   |   |
| Hyperoartia | Petromyzontiformes | Petromyzontidae | Lethenteron appendix | American brook lamprey | Native | Lampetra appendix |   |
| Hyperoartia | Petromyzontiformes | Petromyzontidae | Petromyzon marinus | Sea lamprey | Introduced |   |   |
| Actinopteri | Acipenseriformes | Acipenseridae | Acipenser fulvescens | Lake sturgeon | Native |   |   |
| Actinopteri | Lepisosteiformes | Lepisosteidae | Lepisosteus oculatus | Spotted gar | Native |   |   |
| Actinopteri | Lepisosteiformes | Lepisosteidae | Lepisosteus osseus | Longnose gar | Native |   |   |
| Actinopteri | Amiiformes | Amiidae | Amia ocellicauda | Eyetail bowfin | Native | Amia calva | Name change |
| Actinopteri | Hiodontiformes | Hiodontidae | Hiodon tergisus | Mooneye | Native |   |   |
| Actinopteri | Anguilliformes | Anguillidae | Anguilla rostrata | American eel | Introduced |   |   |
| Actinopteri | Clupeiformes | Clupeidae | Alosa pseudoharengus | Alewife | Introduced |   |   |
| Actinopteri | Clupeiformes | Clupeidae | Dorosoma cepedianum | Gizzard shad | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Carpiodes cyprinus | Quillback | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Catostomus catostomus | Longnose sucker | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Catostomus commersonii | White sucker | Native | Catostomus commersoni |   |
| Actinopteri | Cypriniformes | Catostomidae | Erimyzon claviformis | Western creek chubsucker | Native | Erimyzon oblongus claviformis |   |
| Actinopteri | Cypriniformes | Catostomidae | Erimyzon sucetta | Lake chubsucker | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Hypentelium nigricans | Northern hog sucker | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Ictiobus cyprinellus | Bigmouth buffalo | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Ictiobus niger | Black buffalo | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Minytrema melanops | Spotted sucker | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Moxostoma anisurum | Silver redhorse | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Moxostoma carinatum | River redhorse | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Moxostoma duquesnei | Black redhorse | Native | Moxostoma duquesnii |   |
| Actinopteri | Cypriniformes | Catostomidae | Moxostoma erythrurum | Golden redhorse | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Moxostoma macrolepidotum | Shorthead redhorse | Native |   |   |
| Actinopteri | Cypriniformes | Catostomidae | Moxostoma valenciennesi | Greater redhorse | Native |   |   |
| Actinopteri | Cypriniformes | Cobitidae | Misgurnus anguillicaudatus | Oriental weatherfish | Introduced |   |   |
| Actinopteri | Cypriniformes | Cyprinidae | Carassius auratus | Goldfish | Introduced |   |   |
| Actinopteri | Cypriniformes | Cyprinidae | Cyprinus carpio | Common carp | Introduced |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Campostoma anomalum | Central stoneroller | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Campostoma oligolepis | Largescale stoneroller | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Chrosomus eos | Northern redbelly dace | Native | Phoxinus eos |   |
| Actinopteri | Cypriniformes | Leuciscidae | Chrosomus erythrogaster | Southern redbelly dace | Native | Phoxinus erythrogaster |   |
| Actinopteri | Cypriniformes | Leuciscidae | Chrosomus neogaeus | Finescale dace | Native | Phoxinus neogaeus |   |
| Actinopteri | Cypriniformes | Leuciscidae | Clinostomus elongatus | Redside dace | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Couesius plumbeus | Lake chub | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Cyprinella spiloptera | Spotfin shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Ericymba buccata | Silverjaw minnow | Native | Notropis buccatus |   |
| Actinopteri | Cypriniformes | Leuciscidae | Hudsonius hudsonius | Spottail shiner | Native | Notropis hudsonius | Name change |
| Actinopteri | Cypriniformes | Leuciscidae | Hybognathus hankinsoni | Brassy minnow | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Hybopsis amblops | Bigeye chub | Native | Notropis amblops |   |
| Actinopteri | Cypriniformes | Leuciscidae | Luxilus chrysocephalus | Striped shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Luxilus cornutus | Common shiner | Native | Notropis cornutus |   |
| Actinopteri | Cypriniformes | Leuciscidae | Lythrurus umbratilis | Redfin shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Macrhybopsis storeriana | Silver chub | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Margariscus nachtriebi | Northern pearl dace | Native | Margariscus margarita | Name change |
| Actinopteri | Cypriniformes | Leuciscidae | Miniellus stramineus | Sand shiner | Native | Notropis stramineus | Name change |
| Actinopteri | Cypriniformes | Leuciscidae | Nocomis biguttatus | Hornyhead chub | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Nocomis micropogon | River chub | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notemigonus crysoleucas | Golden shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notropis anogenus | Pugnose shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notropis atherinoides | Emerald shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notropis heterodon | Blackchin shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notropis heterolepis | Blacknose shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notropis photogenis | Silver shiner | Native |   |   |
| Actinopteri | Cypriniformes | Leuciscidae | Notropis rubellus | Rosyface shiner | Native |   |   |

… (94 more rows in the original file)

**Sheet: Changes 2026**

| Change | Was | Now | Why |
|---|---|---|---|
| Name change | Micropterus salmoides | Micropterus nigricans | Kim et al. 2022. M. salmoides is now Florida bass, which we do not have. Anything labelled salmoides from the Great Lakes or Midwest is nigricans. |
| Name change | Amia calva | Amia ocellicauda | Brownstein et al. 2022. Great Lakes bowfin are ocellicauda. Common name changed to Eyetail bowfin. |
| Name change | Notropis hudsonius | Hudsonius hudsonius | Stout et al. 2022, shiner genera. |
| Name change | Notropis volucellus | Paranotropis volucellus | Stout et al. 2022, shiner genera. |
| Name change | Notropis stramineus | Miniellus stramineus | Stout et al. 2022, shiner genera. |
| Name change | Margariscus margarita | Margariscus nachtriebi | Michigan pearl dace are the northern form. Common name changed to Northern pearl dace. |
| New to list |   | Channa argus | State prohibited list, clients keep asking. |
| New to list |   | Mylopharyngodon piceus | Asian carp work; we had the other three already. |
| New to list |   | Silurus glanis | Added with the 2026 watch list. |
| New to list |   | Perca fluviatilis | Added with the 2026 watch list. Need to be able to rule it out on yellow perch hits. |

## tceg\_12S\_2026Q2.fasta

[Open the file](inputs/tceg_12S_2026Q2.fasta) · FASTA file, 67 KB

```
>TC12S-0001;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Acipenseriformes,f:Acipenseridae,g:Acipenser,s:Acipenser_fulvescens;
CACCGCGGTTATACGAGAGGCCCAGTCCTAGCAATCGGCGTAAAGAGTGGTTAGGGGTCATTAGCTAACTAAAGCTGGACACTTTTGGACCGGTCATACGCATTTCAGAGTTAAGAAGCACTCGTACGAAAGTCACTTTAGAACATCTGTACCCACGAAAGCTATGGCA
>TC12S-0002;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Ambloplites,s:Ambloplites_rupestris;
CACCGCGGTTATACGAGAGGCTCAAGGTGATGGACATCGGCGTAAAGGGTGGTTAGGAAAATTTTTTAAACTAAAGCCGAAAGCCTTTAGAACCGTTATACGCGTTCGAAGATAAGAAGCCCCACCACGAAAGTGGCTTTATCTACTTGACCTCACGAAAGCTGTGAAA
>TC12S-0003;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Siluriformes,f:Ictaluridae,g:Ameiurus,s:Ameiurus_melas;
CACCGCGGTTATACGAAAGGTCATAGTTGATAGCCACGGTGTAAAGGGTGGTTAAGGACAATGTAAAAATAAAGAAAAAGTGCCCTTAGGTCATTATACGCACATGGAGGCCCGAAGCCCAATCACGAAAGTAGCTTTATTACACCCTGACTCCACGAAAACTGAGACA
>TC12S-0004;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Siluriformes,f:Ictaluridae,g:Ameiurus,s:Ameiurus_natalis;
CACCGCGGTTATACGAAAGGCCATAATTGATAGCCACGGCGTAAAGGGTGGTTAAGGACAATATAAAAATAAAGAGAAAGGGCCCTTAGGTCATTATACGCACATGGAGGCCCGAAGCCCAATCACGAAAGTAGCTTTATTATACCCCGACTCCACGAAAACTGAGACA
>TC12S-0005;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Amiiformes,f:Amiidae,g:Amia,s:Amia_calva;
CACCGCGGTTATACGAGAGGCTCAAGTTTGATGAATGCCGGCGTAAAGGGTGGTTAAGGATACTTAGCAGACTAAAGACAAATGTTTTCAGAGTGATCATACGCATTTGAAATCTAGGAAGCGCCATACGAAAGTGTCTTTAAAGGGTCTAAGATCACGAAAGCTATGGCA
>TC12S-0006;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Ammocrypta,s:Ammocrypta_pellucida;
CACCGCGGTTATACGAGAGGCCCAAGTTGATTGACAACGGCGTAAAGAGTGGTTAGGGAAAAATAAAACTAAAGACGAACGCCTCCAAGGCTCATTTACGCGCTCGAAGACAAGAAGCCCTACTACGAAAGTGGCTTTATTTTATCCTGGCTCCACGAAAGCTACGATA
>TC12S-0007;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Gasterosteidae,g:Apeltes,s:Apeltes_quadracus;
CACCGCGGTTTTACGAGAGGCCTTACTTGACGTCCAGCGGCGTAAAGAATGGTTAAAGAGATATAAAACTAAAGCCGAACGCCTTTAGGACTAGTCGTACGCTGTCATATATGCGAAGCTCCGCTACGAAAGTACTTTATTTTAGCCAGACTCCACGAAAGCTACGATA
>TC12S-0008;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Percopsiformes,f:Aphredoderidae,g:Aphredoderus,s:Aphredoderus_sayanus;
CACCGCGGTTATACGAGAGGCCCTGATCTAACCGACAGCGGCGTAAAGAGTGCTTAGGAGGATATACAACTAAAGCCGCCTCACCTACAAGGCTGTTATACGCATTCGAAAGCAAGAAGCTTCATACGAAAGCGGCTTTACCTTATACAGATTTCACGGAAGCTGCGATA
>TC12S-0009;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Campostoma,s:Campostoma_oligolepis;
CACCGCGGTTATACGAGAGGCCCTAGTTGATTGTACAACGGCGTAAAGCGTGGTTAAGGATAAATACTAGAATAAAGCTAGTGGCCCCTCGGTTGTCATACGCTTCTAGGCGTCCGAAGCCCTAATACGAAAGTAACTTTAATAGACCCACCTGACCCCACGAAAGCTGGGAAA
>TC12S-0010;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Cyprinidae,g:Carassius,s:Carassius_auratus;
CACCGCGGTTAGACGAGAGGCCCTTGTTGATATTACAGCGGCGTAAAGGGTGGTTAAGGATAATGAAAAATAAAGTCAAATGGCCCTTTGGTCGATATACGCTTCTAGGCGTCCGAAGCCCTAACACGAAAGTAACTTTAATGAGCCCAGCTGACCCCACGAAAGCTGAGAAA
>TC12S-0011;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Catostomidae,g:Carpiodes,s:Carpiodes_cyprinus;
CACCGCGGTTATACGAGAGGCCCTAGTTGATAATATGACGGCGTAAAGGGTGGTTAAGGATAGCAGATATAAAGTCGAATGGCCCTTGGACTGTCATACGCTCCTAGGTGCCCGAAGCCCAACATACGAAAGGGACTTTAAGAAAGCCCGCCTGCCCCCACGAAAGCTGAGAAA
>TC12S-0012;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Catostomidae,g:Catostomus,s:Catostomus_catostomus;
CACCGCGGTTATACGAGAGGCCCTAATTGGTGGTATAACGGCGTAAAGGGTGGTTAAGGAAGCAAACATAAAGTTGGATGGCCCTTTGGTTGTCATACGCTTCTAGATGCCCGAAGCTCAGCATACGAAAGTAACTTTAGGAAAGCCCACCTGACCCCACGAAAGCTGAGAAA
>TC12S-0013;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Catostomidae,g:Catostomus,s:Catostomus_commersonii;
CACCGCGGTTATACGAGAGGCCCTAATTGGTAGTACAACGGCGTAAAGGGTGGTTAAGGAAGCAAAAATAAAGTCGGATGGCCCTTTGGTTGTCGTACGCTTCTAGATGCCCGAAGCTGAGCATACGAAAGTAACTTTAAGAAAGCCCACCTGACCCCACGAAAGCTGTGAAA
>TC12S-0014;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Chrosomus,s:Chrosomus_eos;
CACCGCGGTTATACGAGAGGCCCTGGTTGATTATACGGCGGCGTAAAGGGTGGTTAGAGATAAATACTAAAATAAAGACAAATGGCCCCTCGGCCCGCCATACGCTTCTAGGCGTCCGAAGCCCTAGTACGAAAGTAACTTTAATAGGCCCACCTGGCCCCACGAAAGCTCAGAAA
>TC12S-0015;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Chrosomus,s:Chrosomus_neogaeus;
CACCGCGGTTATACGAGAGGCCCTGGTTGATTATACGGCGGCGTAAAGGGTGGTTAAAGATAAATGCTAAAATAAAGTCAAATGGCCCCTCGGCCCGCCATACGCTTCCAGGCGTCCGAAGCCCTAGTACGAAAGTAACTTTAATAGGCCCACCTGACTCCACGAAAGCTCAGAAA
>TC12S-0016;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_artedi;
CACCGCGGTTATACGAGAGGCCTAAGTTGGGAAATACCGGCGTAAAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTTAAAGCAGTTATACGCATCTGAAAGTTAAGAAGCACCGCTACGAAAGTAGCTTTAAAACATCCGAACCCACGAAAGCTATGGCA
>TC12S-0017;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_artedi;
CACCGCGGTTATACGAGAGGCCTAAGTTGGGAAATGCCGGCGTAAAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTTAAAGCAGTTATACGCATCTGAAAGTTAAGAAGCACCGCTACGAAAGTAGCTTTAAAACATCCGAACCCACGAAAGCTATGGCA
>TC12S-0018;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_clupeaformis;
CACCGCGGTTATACGAGAGGCCTAACTTGGTAAATACCGGCGTACAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTCTAAGCAGTTATACGCATCTGAAAGTTAAGAAGCGCCGCTACGAAAGTAGCTTTAAAACACCCGAACCCACGAAAGCTATGGCA
>TC12S-0019;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_clupeaformis;
CACCGCGGTTATACGAGAGGCCTAAGTTGGTAAATACCGGCGTACAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTCTAAGCAGTTATACGCATCTGAAAGTTAAGAAGCGCCGCTACGAAAGTAGCTTTAAAACACCCGAACCCACGAAAGCTATGGCA
>TC12S-0020;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_hoyi;
CACCGCGGTTATACGAGAGGCCTAAGTTGGGAAATACCGGCGTAAAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTTAAAGCAGTTATACGCATCTGAAAGTTAAGAAGCACCGCTACGAAAGTAGCTTTAAAACATCCGAACCCACGAAAGCTATGGCA
>TC12S-0021;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_kiyi;
CACCGCGGTTATACGAGAGGCCTAAGTTGGGAAATGCCGGCGTAAAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTTAAAGCAGTTATACGCATCTGAAAGTTAAGAAGCACCGCTACGAAAGTAGCTTTAAAACATCCGAACCCACGAAAGCTATGGCA
>TC12S-0022;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Salmoniformes,f:Salmonidae,g:Coregonus,s:Coregonus_zenithicus;
CACCGCGGTTATACGAGAGGCCTAAGTTGGGAAATACCGGCGTAAAGGGTGGTTAGGAATAATTAAGTAACTAAAGCCGGACACTTTTAAAGCAGTTATACGCATCTGAAAGTTAAGAAGCACCGCTACGAAAGTAGCTTTAAAACATCCGAACCCACGAAAGCTATGGCA
>TC12S-0023;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Cottidae,g:Cottus,s:Cottus_bairdii;
CACCGCGGTTATACGAGAGGCCTACGGTGACCGACGGCGGCGTAAAGAGTGGTTAAGGTAACACAAAACTAAGGTCGAATGCTCTCACGACTGTTGTACGCACTCATCGGCATGAAGCCTCTCTACGAAAGTGGCTTTATCCTATTTCTGGATAACACGAAAGCTACGATA
>TC12S-0025;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Cottidae,g:Cottus,s:Cottus_cognatus;
CACCGCGGTTATACGAGAGGCTTACGGTGACCTACGGCGGCGTAAAGAGTGGTTAAGGTAACACAAAACTAAAGTCGACTGCTTTCACGACTGTTGTACGCACTCAGCAGCATGAAGCCTCTCTACGAAAGTGGCTTTATCCTATTTCTGGATAACACGAAAGCTACGATA
>TC12S-0026;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Couesius,s:Couesius_plumbeus;
CACCGCGGTTATACGAGAGGCCCTGGTTGCTTATATAACGGCGTAAAGGGTGGTTAGATATAAATACTAAAATAAAGTCAAATGGACCCTTGGGCGTCATACGCTTCCAGGCGTCCGAAGCCCCAATACGAAAGTGACTTTAATAGACCCGCCTGACCCCACGAAAGCTGAGAAA
>TC12S-0027;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Xenocyprididae,g:Ctenopharyngodon,s:Ctenopharyngodon_idella;
CACCGCGGTTATACGAGAGGCCCTATTTGACTATAGAACGGCGTAAAGGGTGGTTAAAGCCAAATACCAAGATAAAGCCAGATGGCCCCTTAGCCGTCATACGCTTCTTGGCGTCCGAAGCTTTAAGACGAAAGTAACTTTATAGACCCCCCTGACCCCACGAAAGCTGAGAAA
>TC12S-0028;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Gasterosteidae,g:Culaea,s:Culaea_inconstans;
CACCGCGGTTATACGAGAGGCCCAAGTTGACATCCAGCGGCGTAAAGAATGGTTAGGGAGATATAAAACTAAAGTCCAACACTTTTAGGACTAGTCGTACGCCGCCATAAGGTGAAGCTCTGCTACGAAAGTACTTTAATCAAGCCTGACTTCACGAAAGCTACGATA
>TC12S-0029;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Cyprinella,s:Cyprinella_spiloptera;
CACCGCGGTTATACGAGAGGCCCTAGATGATTATATAACAACGTAAAAGGTGGTTAAGGATAAATACTAAAATAAAGTCAAATAGCCCCTTGGCCATCATACGCTTTTAGACGTCTGAAGCCGTAATACGAAAGTGACTTTAATAGACTCACCTGGCCCCACGAAAGCTGAGAAA
>TC12S-0030;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Cyprinidae,g:Cyprinus,s:Cyprinus_carpio;
CACCGCGGTTAGACGAGAGGCCCTAGTTGGTGTTATAACGGCGTAAAGGGTGGTTAAGGACAAATGAAAATAAAGCCACATGGGCCCTTGCCCGTCATACGCTTCTAGGCGTCCGAAGCCCTAATACGAAAGTAACTTTAATGGACTCACCTGGCCCCACGAAAGCTGGGAAA
>TC12S-0031;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Catostomidae,g:Erimyzon,s:Erimyzon_sucetta;
CACCGCGGTTATACGAGAGGCCCTAGTTGGTAGTATAATGGCGTAAAGGGTGGCTAAGAATTGCGAAAATAAAGTCGAATGGCCCTTTGACTGTCATACGCTTCCAGGTGCTCGAAGCCCAATATACGAAAGTAACTTTAAGAAAGCCCACCTAACTCCACGAAAGCTGTGAAA
>TC12S-0032;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Esociformes,f:Esocidae,g:Esox,s:Esox_americanus;
CACCGCGGTTATACGAGACACTCAAGTTGTTAATCACCGGCGTAAAGGGTGGTTAAGAAACACCCATTAACTCAAACCAAACACCTCCCAGGCTGTTATACGCTTCCGGAAGTTTGAAGCCCAAACACGAAAGTGGTTTTATTATATCTGACCCCACGAAAGCTATGATA
>TC12S-0033;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Esociformes,f:Esocidae,g:Esox,s:Esox_lucius;
CACCGCGGTTATACGAGAGACTCAAGTTATTAATCACCGGCGTAAAGGGTGGTTAAGAAACACCCATTAACCAAAACCAAACACCTCCCAGGCTGTTATACGCTTCCGGAAGTCTGAAGCCCAAACACGAAAGTGGATTTATTATATCTGACCTCACGAAAGCTACGATA
>TC12S-0034;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Esociformes,f:Esocidae,g:Esox,s:Esox_masquinongy;
CACCGCGGTTATACGAGAGACTCAAGTTGTTAATCACCGGCGTAAAGGGTGGTTAAGAAACACCCATTAACCAAAACCAAACACCTCCCAGGCTGCTATACGCTTCCGGAAGTCTGAAGCTCAAACACGAAAGTGGTTTTATTACATCTGACCCCACGAAAGCTACGATA
>TC12S-0035;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Etheostoma,s:Etheostoma_blennioides;
CACCGCGGTTATACGAGAGGCTCAAGTTGACAGACAACGGCGTAAAGAGTGGTTAAGGGAATAAAACACTAAAGCTGTACGCCTACAAGGCTGTTATACGCACTCAAAGGCAAGAAGCCACACTACGAAAGTGACTTTATTTTATCCTGACTCCACGAAAGCTACGATA
>TC12S-0036;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Etheostoma,s:Etheostoma_caeruleum;
CACCGCGGTTATACGAGAGGCTCAAGTTGACATACAACGGCGTAAAGAGTGGTTAAAGGAATAGGACACTAAAGCTGTACGCCTACAAGGCTGTTATACGCACTCAGAGGCAAGAAGCCCCACTACGAAAGCGGCTTTATTTTATCCTGACTCCACGAAAGCTACGATA
>TC12S-0037;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Etheostoma,s:Etheostoma_exile;
CACCGCGGTTATACGAGAGGCTCAAGTTGACAGACAACGGCGTAAAGAGTGGTTAAAGGAATAAAACACTAAAGCTGTACGCCTACAAGGCTGTTATACGCACTCAAAGGCAAGAAGCCCCGCTACGAAAGTGGCTTTATTTTGCCCTGACTCCACGAAAGCTACGATA
>TC12S-0038;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Etheostoma,s:Etheostoma_flabellare;
CACCGCGGTTATACGAGAGGCTCAAGTTGACGGACAACGGCGTAAAGAGTGGTTAAAGGAATAGAACACTAAAGCTGTACGCCTACAAGGCTGTTGTACGCACTCAAGGGCAAGAAGCCCCAATACGAAAGTGGCTTTATTTTATCCTGACTCCACGAAAGCTACGATA
>TC12S-0039;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Etheostoma,s:Etheostoma_microperca;
CACCGCGGTTATACGAGAGGCTCAAGTTGACAGACAACGGCGTAAAGAGTGGTTAAAGGAATAGAACACTAAAGCGGTACGCCTACAAGGCTGTTATACGCACTCCAAGGCAAGAAGCCCTACTACGAAAGTGGCTTTATTTTATCGTGACTCCACGAAAGCTACGATA
>TC12S-0040;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Etheostoma,s:Etheostoma_spectabile;
CACCGCGGTTATACGAGAGGCTCAAGTTGACAGAGAACGGCGTAAAGAGTGGTTAAAGGAATAGAACACTAAAGCTGTACGCCTACAAGACTGTTATACGCACTCATAGGCAAGAAGCCTCACTACGAAAGTGGCTTTATTTTATCCTGACTCCACGAAAGCTACGATA
>TC12S-0041;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cyprinodontiformes,f:Fundulidae,g:Fundulus,s:Fundulus_diaphanus;
CACCGCGGTTATACGAGAGGCCCAAGTAGCTTGTTAACGGCGTAAAGAGTGGTTAGGGGAATGTAAAACTAAAGCCATAGCCTCTCAGGTCTGTCGTACGCTTCGAAGGCAGGAAGCCTCAGTTACGAAAGTGGCTTTATTCATTTCGATCCCACGAAAGCTACGATA
>TC12S-0042;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cyprinodontiformes,f:Fundulidae,g:Fundulus,s:Fundulus_notatus;
CACCGCGGTTATACGAGAGGCCCAATTAGCTTGTTAACGGCGTAAAGAGTGGTTAGGGGAATGTAAAACTAAAGCCAAAGCCTCTCAGGTCTGTCATACGCTTCGAAGGCATGAAGCCGCAATTACGAAAGTGGCTTTATTCAGTCCGATCCCACGAAAGCTACGATA
>TC12S-0043;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Gasterosteidae,g:Gasterosteus,s:Gasterosteus_aculeatus;
CACCGCGGTTATACGAGAGGCCCATGGTGACGTCCAGCGGCGTAAAGAATGGTTAGGGAGATATAAAACTAAAGCCGAGCGCCTTTAGGACTTGTTGTACGCCGGCATGGGTGTGAAGCTCCGTTACGAAAGTACTTTACTCTAGCTCGACACCACGAAAGCTATGATA
>TC12S-0044;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Perciformes,f:Percidae,g:Gymnocephalus,s:Gymnocephalus_cernua;
CACCGCGGTTATACGAGAGGCTCAAGTTGGCAAATAACGGCGTAAAGAGTGGTTAGGGGAATATAAAACTAAAGCTGAACGCCTTCAAGGCTATCATACGCACTCAAAGGCAAGAAGCCCCACTACGAAAGTGGTTTTATTTTATCTGACTTCACGAAAGCTATGATA
>TC12S-0045;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Hiodontiformes,f:Hiodontidae,g:Hiodon,s:Hiodon_tergisus;
CACCGCGGTTATACGAGAGGCGCCAAGTCGGTAAGGACCGGCGTAAAGGGTGGTTAGGGATAGTTGACGAACTAAAGGCCAGCGCTCTCAAAATAGTCTTACGCTTCTAAAAACGAAGAAGCTTGTAGACGAAAGCGGCTTTAGTATATCAAAATCCACGAAAGCTATGGCA
>TC12S-0046;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Notropis,s:Notropis_hudsonius;
CACCGCGGTTATACGAGAGGCCCTAGTTGATTAGATAACGGCGTAAAGGGTGGTTAAGGATTAATACCGAAATAAAGTCAAATGGTTCTTTGACCGTTATACGCTTCTAAGCGTCCGAAGCCCTGATACGAAAGTGACTTTAATAGACCCGCCTGACCCCACGAAAGCTGAGAAA
>TC12S-0047;tax=k:Animalia,p:Chordata,c:Hyperoartia,o:Petromyzontiformes,f:Petromyzontidae,g:Ichthyomyzon,s:Ichthyomyzon_fossor;
CACCGCGGTTATACGAGGAGCTTAGACTGATATTAATCGGCGTAAAGTGTGATTAAAATTAATCAATAACTAAAGTTAGATAGCTATTGAGCTGTTATACGCAATTTAAACAAGAAAATAAACTACGAAAGTAACTTTATAATATTTCTAAATTCACGACAGTTAGGAAA
>TC12S-0048;tax=k:Animalia,p:Chordata,c:Hyperoartia,o:Petromyzontiformes,f:Petromyzontidae,g:Ichthyomyzon,s:Ichthyomyzon_unicuspis;
CACCGCGGTTATACGAGGAGCTTAGACTGATATTAATCGGCGTAAAGTGTGATTAAAATTAATCAATAACTAAAGTTAGATAGCTATTGAGCTGTTATACGCAATTTAAACAAGAAAATAAACTACGAAAGTAACTTTATAATATTTCTAAATTCACGACAGTTAGGAAA
>TC12S-0049;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Siluriformes,f:Ictaluridae,g:Ictalurus,s:Ictalurus_punctatus;
CACCGCGGTTATACGAAAGGACCTAGTTGATAGCCACGGCGTAAAGGGTGGTTATGGACAATATAAAGATAAAGCCAAAGGGCGCTTAGGCCGTTATACGCATCCGGAAACCCGAAGCCCAATCACGAAAGTAGCTTTATTACTCTCCGACTCCACGAAAACTGGGACA
>TC12S-0050;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Catostomidae,g:Ictiobus,s:Ictiobus_niger;
CACCGCGGTTATACGAGAGGCCCTAATTGACAGTATATCGGCGTAAAGGGTGGTTAAGGATAGCAGAAATAAAGTCGAATGGCCATCTGGCCGTTATACGCTTCTAGGTGTCCGAAGCCCAATGTACGAAAGTAACTTTATGAAAGCCCACCTGACCTCACGAAAGCTGAGAAA
>TC12S-0051;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Atheriniformes,f:Atherinopsidae,g:Labidesthes,s:Labidesthes_sicculus;
CACCGCGGTTATACGAGAGGCTCAGGTTGACGTACTAACGGCGTAAAGAGTAGTTATGGGAACGTGCTACTAAAGTAAAGGGCTAGCAAGGCTGCTATACGCACATGAAGGGAAGAAGCCCCGACTACGAAAGTGCCTTTATTCTATCTTAATCCCACGAAAGCTGCGATA
>TC12S-0052;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Lepisosteiformes,f:Lepisosteidae,g:Lepisosteus,s:Lepisosteus_oculatus;
CACCGCGGTTATACGAGAGGCTCGACTTGAAAAGCATCGGCCGTAAAGGGTGGTTAGGGATGATTTGGCTAACTAAAGCCAAGTGCTTTCGAGGCAATTATACGCATTCCACGGTTAGTAAGCATCACTACGAAAGCAGCTTTAAACCAGCTAGGTTCACGAAAGCTATGGCA
>TC12S-0053;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Lepisosteiformes,f:Lepisosteidae,g:Lepisosteus,s:Lepisosteus_osseus;
CACCGCGGTTATACGAGAGGCTCCCCTTGACAAGCATCGGCCGTAAAGAGTGGTTAGGGATGATTTGACTAACTAAAGCCAAGCGCTTTCGAGGCAATTATACGCGTTCCACGGTTAGTAAGCATCACTACGAAAGCAACTTTAAACCAGCTAGGTTCACGAAAGCTATGGCA
>TC12S-0054;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Lepomis,s:Lepomis_cyanellus;
CACCGCGGTTATACGAGAGGCTTAAGTTGATAGACGTCGGCGTAAAGGGTGGTTAGAAAAATTTTTTAGACTAAAGCCGAACGCCTCCAGAGCCGTTATACGCATCCGAAGGTAAGAAGCCCCACTACGAAAGTGGCTTTACTAACTTTTACCTCACGAAAGCTATGAAA
>TC12S-0056;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Lepomis,s:Lepomis_gibbosus;
CACCGCGGTTATACGAGAGGCTTAGGTTGATAGACGTCGGCGTAAAGGGTGGTTAGAAAAATTTTTTGGACTAAAGCCGGACGCCTTCAGAGCCGTTATACGCATCCGAAGATAAGAAGCCCCACCACGAAAGTGGCTTTACTAACTCTTACCTCACGAAAGCTGTGAAA
>TC12S-0057;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Lepomis,s:Lepomis_gulosus;
CACCGCGGTTATACGAGAGGCTTAAGTTGATAGATGTCGGCGTAAAGGGTGGTTAGAAAAATTTTTTAGACTAAAGCTGAATGCCTTCAGAGCCGTCATACGCATCCGAAGGTAAGAAGCCCCACCACGAAAGTGGCTTTACTAACTCTTACCTCACGAAAGCTGTGAAA
>TC12S-0058;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Lepomis,s:Lepomis_humilis;
CACCGCGGTTATACGAGAGGCTTAAGTTGATAGACGTCGGCGTAAAGGGTGGTTAGAAATATTTATTAGACTAAAGCCGAACGCCTTCAGAGCCGTTATACGCATCCGAAGGTAAGAAGCCCCACCACGAAAGTGGCTTTATTAACTCTCACCTCACGAAAGCTGTGAAA
>TC12S-0059;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Lepomis,s:Lepomis_microlophus;
CACCGCGGTTATACGAGAGGCTTAAGTTGATAAACGTCGGCGTAAAGGGTGGTTAGAAAAATTTTTTAGACTAAAGCCGAGCGCCTTCAGAGCCGTTATACGCATCCGAAGGTAAGAAGCCCCCCCACGAAAGTAGCTTTACTAACTCTTACCTCACGAAAGCTGTGAAA
>TC12S-0060;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Lepomis,s:Lepomis_peltastes;
CACCGCGGTTATACGAGAGGCTTAAGTTGATAGACGTCGGCGTAAAGGGTGGTTAGAAAAATTTTTTAGACTAAAGCCGAACGCCTTCAGAGCCGTTATACGCATTCGACGGTAAGAAGCCCCACTACGAAAGTGGCTTTACTAACGCTTACCTCACGAAAGCTGTGAAA
>TC12S-0061;tax=k:Animalia,p:Chordata,c:Hyperoartia,o:Petromyzontiformes,f:Petromyzontidae,g:Lethenteron,s:Lethenteron_appendix;
CACCGCGGTTATACGAGCAGCTCAAACTAATATCAATCGGCGTAAAGCGTGATTAAAATCAATTATTAACTAAAGTTAAATATTTGTTGAGCTGTTATACGCAACTTAAGCAAGAAACTAAAGACGAAAGTAACTTTATAATATTTTTGAATGTACGACAGTTAAGAAA
>TC12S-0062;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Gadiformes,f:Lotidae,g:Lota,s:Lota_lota;
CACCGCGGTTATACGAGAGGCTCAGGTTGATAAGATAACGGCGTAAAGAGTGGTTAGGGGAATACAACACTAAAGCCGGATACTTTTAAAATCTTCTATACGCCCTCGAAAGGAAGAAGCTCTGCCACGAAAGTAGCTTTATGCTATTTTGGCTCCACGAAAGCTACGATA
>TC12S-0063;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Luxilus,s:Luxilus_chrysocephalus;
CACCGCGGTTATACGAGAGGCCCTAATTGATTATATAGCGGCGTAAAGAGTGGTTAAGGATAAGTACTAAAATAAAGTCGAATGGCCCCTTGGACGTCGTACGCTTCTAAGCGTCCGAAGCCCTAAGACGAAAGTAACTTTAATAGACCCACCTGACCCCACGAAAGCTAGGAAA
>TC12S-0064;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Luxilus,s:Luxilus_cornutus;
CACCGCGGTTATACGAGAGGCCCTAATTGATTATATAACGGCGTAAAGAGTGGTTAAGGAGAAATACTAAAATAAAGTTGAATGCCCCCTTGGACGTCGTACGCTCCTAGGCATCCGAAGCCCTAAGACGAAAGTAACTTTAATAGACCCACCTGACCCCACGAAAGCTAGGAAA
>TC12S-0065;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Lythrurus,s:Lythrurus_umbratilis;
CACCGCGGTTATACGAGAGGCCCTAGTTGATTATATGACGGCGTAAAGGGCGGTGAAGTATGAATACTAAAATAAAGTCAAATGACCTCTTGGCCATTATACGCTTTTAGGCGTCCGAAGCCCTAATACGAAAGTAACTTTAATCGATCCACCTGACCCCACGAAAGCTGAGAAA
>TC12S-0066;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Margariscus,s:Margariscus_margarita;
CACCGCGGTTATACGAGAGGCTCCAGTTGATTGATTAACGGCGTAAAGGGTGGTTAAGGATAATCACTAAAATAAAGTCAAATGGCCCCTTGACCATCATACGCTCCTAGGCGTCCGAAGCCCTAGTACGAAAGTAACTTTAATAGACCCACCTGAGCCCACGAAAGCTGAGAAA
>TC12S-0067;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Micropterus,s:Micropterus_dolomieu;
CACCGCGGTTATACGAGAGGCCCAGGCTAATAGACATCGGCGTAAAGGGTGGTTAGGAAAATTATTTAAACTAAAGCCGAACGCCTTCAGAACTGTCATACGCATCCGGAAGGCAAGAAGCCCCACCACGAAAGTGGCTTTACGTATCCTGGCTCCACGAAAGCTGTGAAA
>TC12S-0068;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Centrarchiformes,f:Centrarchidae,g:Micropterus,s:Micropterus_salmoides;
CACCGCGGTTATACGAGAGGCTCAAGCTAATAGACACCGGCGTAAAGGGTGGTTAGGAAAATTTTTTAAACTAAAGCCGAACGCCTTCAGAACTGTCATACGCATACGGAAGGCAAGAAGCCCCACCACGAAAGTGGCTTTACTTATCCTAGCCCCACGAAAGCTGTGAAA
>TC12S-0069;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Leuciscidae,g:Notropis,s:Notropis_stramineus;
CACCGCGGTTATACGAGAGGCCCTAGTTGATTAGATGACGGCGTAAAGAGTGGTTAAGGATGAACACTAAAATAAAGTCAAATGGCCCCTCGGCCATCATACGCTTCCGGGCGTCCGAAGCGCTAATACGAAAGTAACTTTAATAGACCCACCTGACCCCACGAAAGCTGAGAAA
>TC12S-0070;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Catostomidae,g:Minytrema,s:Minytrema_melanops;
CACCGCGGTTATACGAGAGGCCTTAGTTAGTAATACAACGGCGTAAAGGGTAGCTAGGGGTAGCAAAAATAAAGTAGAGTGGCCCTTTGGCTGCCATACGCTTCTAGGTGTCCGAAGCCCAATATACGAAAGTAACTTTAAGAAAGCCCACCTGACCCCACGAAAGCTTAGAAA
>TC12S-0071;tax=k:Animalia,p:Chordata,c:Actinopteri,o:Cypriniformes,f:Cobitidae,g:Misgurnus,s:Misgurnus_anguillicaudatus;
CACCGCGGTTATACGAGAGGCCTAAGATGATAGTATAGCGGCGTAAAGCGGTGTTTAAAGATGGCGAAGATAAAGTCGAATGGCCCGCTAGGCTATCATACGCTTTTGGATGTCCGAAGCCCGACGCACGAAAGCAGCTTTAAGAGGGCTTAAACTGGCCCCACGAAAGCTGGGAAA

… (the rest is in the original file)
```

## tceg\_12S\_2026Q2.sqlite

[Open the file](inputs/tceg_12S_2026Q2.sqlite) · SQLite database, 236 KB

**Table: taxon** (148 rows)

| taxon\_id | scientific\_name | common\_name | class | order | family | genus | checklist\_status | added\_release | updated\_release |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Ichthyomyzon castaneus | Chestnut lamprey | Hyperoartia | Petromyzontiformes | Petromyzontidae | Ichthyomyzon | Native | 2023Q4 | 2023Q4 |
| 2 | Ichthyomyzon fossor | Northern brook lamprey | Hyperoartia | Petromyzontiformes | Petromyzontidae | Ichthyomyzon | Native | 2023Q4 | 2023Q4 |
| 3 | Ichthyomyzon unicuspis | Silver lamprey | Hyperoartia | Petromyzontiformes | Petromyzontidae | Ichthyomyzon | Native | 2023Q4 | 2023Q4 |
| 4 | Lethenteron appendix | American brook lamprey | Hyperoartia | Petromyzontiformes | Petromyzontidae | Lethenteron | Native | 2023Q4 | 2023Q4 |
| 5 | Petromyzon marinus | Sea lamprey | Hyperoartia | Petromyzontiformes | Petromyzontidae | Petromyzon | Introduced | 2023Q4 | 2023Q4 |
| 6 | Acipenser fulvescens | Lake sturgeon | Actinopteri | Acipenseriformes | Acipenseridae | Acipenser | Native | 2023Q4 | 2023Q4 |
| 7 | Lepisosteus oculatus | Spotted gar | Actinopteri | Lepisosteiformes | Lepisosteidae | Lepisosteus | Native | 2023Q4 | 2023Q4 |
| 8 | Lepisosteus osseus | Longnose gar | Actinopteri | Lepisosteiformes | Lepisosteidae | Lepisosteus | Native | 2023Q4 | 2023Q4 |
| 9 | Amia calva | Bowfin | Actinopteri | Amiiformes | Amiidae | Amia | Native | 2023Q4 | 2023Q4 |
| 10 | Hiodon tergisus | Mooneye | Actinopteri | Hiodontiformes | Hiodontidae | Hiodon | Native | 2023Q4 | 2023Q4 |
| 11 | Anguilla rostrata | American eel | Actinopteri | Anguilliformes | Anguillidae | Anguilla | Introduced | 2023Q4 | 2023Q4 |
| 12 | Alosa pseudoharengus | Alewife | Actinopteri | Clupeiformes | Clupeidae | Alosa | Introduced | 2023Q4 | 2023Q4 |
| 13 | Dorosoma cepedianum | Gizzard shad | Actinopteri | Clupeiformes | Clupeidae | Dorosoma | Native | 2023Q4 | 2023Q4 |
| 14 | Carpiodes cyprinus | Quillback | Actinopteri | Cypriniformes | Catostomidae | Carpiodes | Native | 2023Q4 | 2023Q4 |
| 15 | Catostomus catostomus | Longnose sucker | Actinopteri | Cypriniformes | Catostomidae | Catostomus | Native | 2023Q4 | 2023Q4 |

… (133 more rows in the original file)

**Table: synonym** (30 rows)

| name | taxon\_id | added\_release |
|---|---|---|
| Lampetra appendix | 4 | 2023Q4 |
| Catostomus commersoni | 16 | 2023Q4 |
| Erimyzon oblongus claviformis | 17 | 2023Q4 |
| Moxostoma duquesnii | 25 | 2023Q4 |
| Phoxinus eos | 34 | 2024Q3 |
| Phoxinus erythrogaster | 35 | 2023Q4 |
| Phoxinus neogaeus | 36 | 2024Q3 |
| Notropis buccatus | 40 | 2023Q4 |
| Notropis amblops | 43 | 2023Q4 |
| Notropis cornutus | 45 | 2023Q4 |
| Notropis emiliae | 59 | 2023Q4 |
| Rhinichthys atratulus obtusus | 64 | 2023Q4 |
| Ctenopharyngodon idellus | 68 | 2023Q4 |
| Aristichthys nobilis | 70 | 2023Q4 |
| Ictalurus melas | 71 | 2023Q4 |

… (15 more rows in the original file)

**Table: ref\_seq** (244 rows)

| ref\_id | taxon\_id | accession | source | specimen\_voucher | locality | insert\_seq | insert\_len | status | added\_release | retired\_release | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TC12S-0001 | 6 | KY310010.1 | GenBank |   | USA: Michigan, Saginaw Bay | CACCGCGGTTATACGAGAGGCCCAGTCCTAGCAATCGGCGTAAAGAGTGGTTAGGGGTCATTAGCTAACTAAAGCTGGACACTTTTGGACCGGTCATACGCATTTCAGAGTTAAGAAGCACTCGTACGAAAGTCACTTTAGAACATCTGTACCCACGAAAGCTATGGCA | 169 | active | 2023Q4 |   |   |
| TC12S-0002 | 113 | KY436543.2 | GenBank |   | USA: Michigan, Huron River | CACCGCGGTTATACGAGAGGCTCAAGGTGATGGACATCGGCGTAAAGGGTGGTTAGGAAAATTTTTTAAACTAAAGCCGAAAGCCTTTAGAACCGTTATACGCGTTCGAAGATAAGAAGCCCCACCACGAAAGTGGCTTTATCTACTTGACCTCACGAAAGCTGTGAAA | 169 | active | 2023Q4 |   |   |
| TC12S-0003 | 71 | MG826230.1 | GenBank | GLTC:Fish:10278 | USA: Minnesota, St. Croix River | CACCGCGGTTATACGAAAGGTCATAGTTGATAGCCACGGTGTAAAGGGTGGTTAAGGACAATGTAAAAATAAAGAAAAAGTGCCCTTAGGTCATTATACGCACATGGAGGCCCGAAGCCCAATCACGAAAGTAGCTTTATTACACCCTGACTCCACGAAAACTGAGACA | 169 | active | 2023Q4 |   |   |
| TC12S-0004 | 72 | MN187358.2 | GenBank | GLTC:Fish:14364 | USA: New York, Oneida Lake | CACCGCGGTTATACGAAAGGCCATAATTGATAGCCACGGCGTAAAGGGTGGTTAAGGACAATATAAAAATAAAGAGAAAGGGCCCTTAGGTCATTATACGCACATGGAGGCCCGAAGCCCAATCACGAAAGTAGCTTTATTATACCCCGACTCCACGAAAACTGAGACA | 169 | active | 2023Q4 |   |   |
| TC12S-0005 | 9 | TCEG-F-0101 | TCEG voucher | TCEG-F-0101 | USA: Michigan, Grand River | CACCGCGGTTATACGAGAGGCTCAAGTTTGATGAATGCCGGCGTAAAGGGTGGTTAAGGATACTTAGCAGACTAAAGACAAATGTTTTCAGAGTGATCATACGCATTTGAAATCTAGGAAGCGCCATACGAAAGTGTCTTTAAAGGGTCTAAGATCACGAAAGCTATGGCA | 171 | active | 2023Q4 |   |   |
| TC12S-0006 | 125 | KY707401.2 | GenBank | UMFB:Fish:9885 | USA: Michigan, Saginaw Bay | CACCGCGGTTATACGAGAGGCCCAAGTTGATTGACAACGGCGTAAAGAGTGGTTAGGGAAAAATAAAACTAAAGACGAACGCCTCCAAGGCTCATTTACGCGCTCGAAGACAAGAAGCCCTACTACGAAAGTGGCTTTATTTTATCCTGGCTCCACGAAAGCTACGATA | 169 | active | 2023Q4 |   |   |
| TC12S-0007 | 145 | MT358337.1 | GenBank | UMFB:Fish:10841 | USA: Ohio, Maumee River | CACCGCGGTTTTACGAGAGGCCTTACTTGACGTCCAGCGGCGTAAAGAATGGTTAAAGAGATATAAAACTAAAGCCGAACGCCTTTAGGACTAGTCGTACGCTGTCATATATGCGAAGCTCCGCTACGAAAGTACTTTATTTTAGCCAGACTCCACGAAAGCTACGATA | 169 | active | 2023Q4 |   |   |
| TC12S-0008 | 100 | MG421081.1 | GenBank | UMFB:Fish:15248 | USA: Michigan, Huron River | CACCGCGGTTATACGAGAGGCCCTGATCTAACCGACAGCGGCGTAAAGAGTGCTTAGGAGGATATACAACTAAAGCCGCCTCACCTACAAGGCTGTTATACGCATTCGAAAGCAAGAAGCTTCATACGAAAGCGGCTTTACCTTATACAGATTTCACGGAAGCTGCGATA | 170 | active | 2023Q4 |   |   |
| TC12S-0009 | 33 | MT786385.1 | GenBank | OFT:Fish:19858 | USA: Illinois, Fox River | CACCGCGGTTATACGAGAGGCCCTAGTTGATTGTACAACGGCGTAAAGCGTGGTTAAGGATAAATACTAGAATAAAGCTAGTGGCCCCTCGGTTGTCATACGCTTCTAGGCGTCCGAAGCCCTAATACGAAAGTAACTTTAATAGACCCACCTGACCCCACGAAAGCTGGGAAA | 174 | active | 2023Q4 |   |   |
| TC12S-0010 | 30 | MT171625.1 | GenBank | LENF:Fish:19807 | USA: Minnesota, St. Croix River | CACCGCGGTTAGACGAGAGGCCCTTGTTGATATTACAGCGGCGTAAAGGGTGGTTAAGGATAATGAAAAATAAAGTCAAATGGCCCTTTGGTCGATATACGCTTCTAGGCGTCCGAAGCCCTAACACGAAAGTAACTTTAATGAGCCCAGCTGACCCCACGAAAGCTGAGAAA | 173 | active | 2023Q4 |   |   |
| TC12S-0011 | 14 | MN415059.1 | GenBank | LENF:Fish:2392 | USA: Michigan, Grand River | CACCGCGGTTATACGAGAGGCCCTAGTTGATAATATGACGGCGTAAAGGGTGGTTAAGGATAGCAGATATAAAGTCGAATGGCCCTTGGACTGTCATACGCTCCTAGGTGCCCGAAGCCCAACATACGAAAGGGACTTTAAGAAAGCCCGCCTGCCCCCACGAAAGCTGAGAAA | 174 | active | 2023Q4 |   |   |
| TC12S-0012 | 15 | TCEG-F-0104 | TCEG voucher | TCEG-F-0104 | USA: Michigan, Saginaw Bay | CACCGCGGTTATACGAGAGGCCCTAATTGGTGGTATAACGGCGTAAAGGGTGGTTAAGGAAGCAAACATAAAGTTGGATGGCCCTTTGGTTGTCATACGCTTCTAGATGCCCGAAGCTCAGCATACGAAAGTAACTTTAGGAAAGCCCACCTGACCCCACGAAAGCTGAGAAA | 173 | active | 2023Q4 |   |   |
| TC12S-0013 | 16 | TCEG-F-0108 | TCEG voucher | TCEG-F-0108 | USA: Michigan, Saginaw Bay | CACCGCGGTTATACGAGAGGCCCTAATTGGTAGTACAACGGCGTAAAGGGTGGTTAAGGAAGCAAAAATAAAGTCGGATGGCCCTTTGGTTGTCGTACGCTTCTAGATGCCCGAAGCTGAGCATACGAAAGTAACTTTAAGAAAGCCCACCTGACCCCACGAAAGCTGTGAAA | 173 | active | 2023Q4 |   |   |
| TC12S-0014 | 34 | TCEG-F-0115 | TCEG voucher | TCEG-F-0115 | USA: Michigan, Flint River | CACCGCGGTTATACGAGAGGCCCTGGTTGATTATACGGCGGCGTAAAGGGTGGTTAGAGATAAATACTAAAATAAAGACAAATGGCCCCTCGGCCCGCCATACGCTTCTAGGCGTCCGAAGCCCTAGTACGAAAGTAACTTTAATAGGCCCACCTGGCCCCACGAAAGCTCAGAAA | 176 | active | 2023Q4 |   |   |
| TC12S-0015 | 36 | TCEG-F-0121 | TCEG voucher | TCEG-F-0121 | USA: Michigan, Shiawassee River | CACCGCGGTTATACGAGAGGCCCTGGTTGATTATACGGCGGCGTAAAGGGTGGTTAAAGATAAATGCTAAAATAAAGTCAAATGGCCCCTCGGCCCGCCATACGCTTCCAGGCGTCCGAAGCCCTAGTACGAAAGTAACTTTAATAGGCCCACCTGACTCCACGAAAGCTCAGAAA | 176 | active | 2023Q4 |   |   |

… (229 more rows in the original file)

**Table: ref\_support** (210 rows)

| ref\_id | accession | source | specimen\_voucher | locality | added\_release |
|---|---|---|---|---|---|
| TC12S-0014 | MG725521.1 | GenBank | GLTC:Fish:21388 | USA: Wisconsin, Green Bay | 2023Q4 |
| TC12S-0043 | MN784887.1 | GenBank |   | USA: Minnesota, St. Croix River | 2023Q4 |
| TC12S-0060 | KY802588.1 | GenBank |   | Canada: Ontario, Lake Huron | 2023Q4 |
| TC12S-0061 | MT441010.1 | GenBank | OFT:Fish:23842 | USA: Michigan, Shiawassee River | 2023Q4 |
| TC12S-0064 | MT242430.1 | GenBank | LENF:Fish:15927 | USA: Wisconsin, Wolf River | 2023Q4 |
| TC12S-0078 | KY922821.1 | GenBank | LENF:Fish:22588 | USA: Wisconsin, Wolf River | 2023Q4 |
| TC12S-0096 | KY499416.1 | GenBank |   | Canada: Ontario, Lake Huron | 2023Q4 |
| TC12S-0110 | MN629776.1 | GenBank | LENF:Fish:10568 | USA: Wisconsin, Wolf River | 2023Q4 |
| TC12S-0119 | MT257566.1 | GenBank | UMFB:Fish:10153 | Canada: Ontario, Lake Huron | 2023Q4 |
| TC12S-0013 | OP204646.1 | GenBank | GLTC:Fish:19107 | USA: Indiana, Tippecanoe River | 2024Q1 |
| TC12S-0019 | OP451702.1 | GenBank | GLTC:Fish:4179 | USA: Michigan, Lake Superior | 2024Q1 |
| TC12S-0070 | OP258103.1 | GenBank | LENF:Fish:23743 | USA: Indiana, Tippecanoe River | 2024Q1 |
| TC12S-0075 | OP797385.1 | GenBank | GLTC:Fish:3717 | USA: Michigan, Flint River | 2024Q1 |
| TC12S-0081 | OP617665.1 | GenBank | OFT:Fish:3426 | USA: Michigan, Saginaw Bay | 2024Q1 |
| TC12S-0088 | OP462933.1 | GenBank | OFT:Fish:14556 | USA: Michigan, Grand River | 2024Q1 |

… (195 more rows in the original file)

**Table: release** (11 rows)

| release | release\_date | n\_active | n\_taxa | prepared\_by | note |
|---|---|---|---|---|---|
| 2023Q4 | 2023-10-16 | 125 | 110 | JT | Initial load |
| 2024Q1 | 2024-01-19 | 137 | 113 | JT |   |
| 2024Q2 | 2024-04-19 | 148 | 117 | JT |   |
| 2024Q3 | 2024-07-19 | 162 | 123 | BF | Chrosomus names updated |
| 2024Q4 | 2024-10-18 | 173 | 126 | BF |   |
| 2025Q1 | 2025-01-17 | 178 | 128 | BF | Tubenose goby name updated |
| 2025Q2 | 2025-04-18 | 187 | 129 | BF |   |
| 2025Q3 | 2025-07-18 | 201 | 129 | BF |   |
| 2025Q4 | 2025-10-17 | 216 | 134 | BF |   |
| 2026Q1 | 2026-01-16 | 228 | 137 | BF |   |
| 2026Q2 | 2026-04-17 | 237 | 137 | BF | 2 rows on hold for JT |

**Table: changelog** (462 rows)

| log\_id | release | action | ref\_id | taxon\_id | detail |
|---|---|---|---|---|---|
| 1 | 2023Q4 | add | TC12S-0001 | 6 | KY310010.1 |
| 2 | 2023Q4 | add | TC12S-0002 | 113 | KY436543.2 |
| 3 | 2023Q4 | add | TC12S-0003 | 71 | MG826230.1 |
| 4 | 2023Q4 | add | TC12S-0004 | 72 | MN187358.2 |
| 5 | 2023Q4 | add | TC12S-0005 | 9 | TCEG-F-0101 |
| 6 | 2023Q4 | add | TC12S-0006 | 125 | KY707401.2 |
| 7 | 2023Q4 | add | TC12S-0007 | 145 | MT358337.1 |
| 8 | 2023Q4 | add | TC12S-0008 | 100 | MG421081.1 |
| 9 | 2023Q4 | add | TC12S-0009 | 33 | MT786385.1 |
| 10 | 2023Q4 | add | TC12S-0010 | 30 | MT171625.1 |
| 11 | 2023Q4 | add | TC12S-0011 | 14 | MN415059.1 |
| 12 | 2023Q4 | add | TC12S-0012 | 15 | TCEG-F-0104 |
| 13 | 2023Q4 | add | TC12S-0013 | 16 | TCEG-F-0108 |
| 14 | 2023Q4 | add | TC12S-0014 | 34 | TCEG-F-0115 |
| 15 | 2023Q4 | add | TC12S-0015 | 36 | TCEG-F-0121 |

… (447 more rows in the original file)

## tceg\_voucher\_log\_2026-06.xlsx

[Open the file](inputs/tceg_voucher_log_2026-06.xlsx) · Excel workbook, 7 KB

**Sheet: Vouchers**

| TCEG voucher log, May-June 2026 tissues, 12S MiFish-U, Sanger both directions. Sequenced 2026-06-24. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Voucher | Field ID | Scientific name | Site | County | Date | Gear | TL (mm) | Tissue | Photo | Seq | Notes |
| TCEG-F-0512 | Western creek chubsucker | Erimyzon claviformis | Prairie Lake outlet, Kalamazoo Co. | Kalamazoo | 2026-05-19 | Backpack EF | 112 | Fin clip | IMG\_2204.jpg | OK |   |
| TCEG-F-0513 | Western creek chubsucker | Erimyzon claviformis | Prairie Lake outlet, Kalamazoo Co. | Kalamazoo | 2026-05-19 | Backpack EF | 97 | Fin clip | IMG\_2208.jpg | OK |   |
| TCEG-F-0514 | Starhead topminnow | Fundulus dispar | Prairie Lake outlet, Kalamazoo Co. | Kalamazoo | 2026-05-19 | Dip net | 48 | Whole, EtOH | IMG\_2212.jpg | OK |   |
| TCEG-F-0515 | Southern redbelly dace | Chrosomus erythrogaster | Shiawassee River at Owosso | Shiawassee | 2026-05-27 | Barge EF | 88 | Fin clip | IMG\_2216.jpg | OK |   |
| TCEG-F-0516 | Hornyhead chub | Nocomis biguttatus | Shiawassee River at Owosso | Shiawassee | 2026-05-27 | Barge EF | 131 | Fin clip | IMG\_2216.jpg | OK |   |
| TCEG-F-0517 | Eastern sand darter | Ammocrypta pellucida | Cass River at Frankenmuth | Saginaw | 2026-06-02 | Seine | 56 | Whole, EtOH | IMG\_2220.jpg | OK |   |
| TCEG-F-0518 | Johnny darter | Etheostoma nigrum | Cass River at Frankenmuth | Saginaw | 2026-06-02 | Seine | 51 | Whole, EtOH | IMG\_2224.jpg | OK |   |
| TCEG-F-0519 | Golden redhorse | Moxostoma erythrurum | Cass River at Frankenmuth | Saginaw | 2026-06-02 | Barge EF | 74 | Fin clip | none | OK | YOY, fin clip only |
| TCEG-F-0520 | Blackside darter | Percina maculata | Cass River at Frankenmuth | Saginaw | 2026-06-02 | Seine | 63 | Fin clip | IMG\_2228.jpg | OK | Weak rev read |
| TCEG-F-0521 | White sucker | Catostomus commersonii | Flint River below Mott Dam | Genesee | 2026-06-04 | Barge EF | 288 | Fin clip | IMG\_2232.jpg | OK |   |
| TCEG-F-0522 | Largemouth bass | Micropterus salmoides | Flint River below Mott Dam | Genesee | 2026-06-04 | Barge EF | 305 | Fin clip | IMG\_2236.jpg | OK |   |
| TCEG-F-0523 | Yellow perch | Perca flavescens | Saginaw Bay, Wigwam Bay | Arenac | 2026-06-09 | Fyke net | 176 | Fin clip | IMG\_2240.jpg | OK |   |
| TCEG-F-0524 | Round goby | Neogobius melanostomus | Saginaw Bay, Wigwam Bay | Arenac | 2026-06-09 | Fyke net | 84 | Fin clip | IMG\_2240.jpg | OK |   |
| TCEG-F-0525 | Black buffalo | Ictiobus niger | Saginaw Bay, Wigwam Bay | Arenac | 2026-06-09 | Fyke net | 512 | Fin clip | IMG\_2244.jpg | Failed | No product. Re-extract in August batch |

## tceg\_vouchers\_2026-06.fasta

[Open the file](inputs/tceg_vouchers_2026-06.fasta) · FASTA file, 3 KB

```
>TCEG-F-0512 MiFish-U consensus 222 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCTAGTTGATAGTATAATGGCGTAAAGG
GTGGCTAAGGATTGCAAAAATAAAGTCGAATGGCCCTATGACTATCATACGCTTCCAGGTGCCCGAAGCC
CAATATACGAAAGTAACTTTAAGAAAGCTCACCTGACTCCACGAAAGCTGTGAAACAAACTGGGATTAGA
TACCCCACTATG
>TCEG-F-0513 MiFish-U consensus 222 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCTAGTTGATAGTATAATGGCGTAAAGG
GTGGCTAAGGATTGCAAAAATAAAGTCGAATGGCCCTATGACTATCATACGCTTCCAGGTGCCCGAAGCC
CAATATACGAAAGTAACTTTAAGAAAGCTCACCTGACTCCACGAAAGCTGTGAAACAAACTGGGATTAGA
TACCCCACTATG
>TCEG-F-0514 MiFish-U consensus 216 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCAAGTAGATTGTTAACGGCGTAAAGAG
TGGTTAGGGGGATGTAAAACTAAAGCCAAAGCCTCTCAGGTCTGTCATACGCTTCGAAGGCAGGAAGCCT
CAATTACGAAAGTGGCTTTATCCACTCCGATCCCACGAAAGCTACGATACAAACTGGGATTAGATACCCC
ACTATG
>TCEG-F-0515 MiFish-U consensus 224 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCTGGTTGATTATACGGCGGCGTAAAGG
GTGGTTAAAGATAAATACTGAAATAAAGTCAAATGGCCCCTCAGCCCACCATACGCTTCTAGGCGTCTGA
AGCCCTAATACGAAAGTAACTTTAATAGGCCCAGCTGACCCCACGAAAGCTTAGAAACAAACTGGGATTA
GATACCCCACTATG
>TCEG-F-0516 MiFish-U consensus 222 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGTCCTAGTTAGTTGTACAACGGCGTAAAGG
GTGGTTAATAGTAAATACTAAAATAAAGTCAAATGGTCCCTTGCCGTCGTACGCTTCTAGGCGTCAGAAG
CCCTAATACGAAAGTAACTTTAATAGACCCACCTCTCCCCACGAAAGCTGGGAAACAAACTGGGATTAGA
TACCCCACTATG
>TCEG-F-0517 MiFish-U consensus 217 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCAAGTTGATTGACAACGGCGTAAAGAG
TGGTTAGGGAAAAATAATACTAAAGACGAACGCCTCCAAGGCTCATTTACGCGCTCGAAGACAAGAAGCC
CTACTACGAAAGTGGCTTTATTTTATCCTGGCTCCACGAAAGCTACGATACAAACTGGGATTAGATACCC
CACTATG
>TCEG-F-0518 MiFish-U consensus 217 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCTGAAATTGACAGACAACGGCGTAAAGAG
TGGTTAAAGGTATAGAACACTAAAGCTGTACGCCTACAAGGCTGTTATACGCACTCAAAAGCAAGAAGCC
CCACTACGAAAGTGGCTTTATTTTATCCTGACTCCACGAAAGCTACGATACAAACTGGGATTAGATACCC
CACTATG
>TCEG-F-0519 MiFish-U consensus 221 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCACTAATTGGTAGTACAACGGCGTAAAGG
GTGGTTAAGGAAGCAAAAATAAAGTCGGATGGCCCTTTGGTTGTCGTACGCTTCTAGATGCCCGAAGCTG
AGCATACGAAAGTAACTTTAAGAAAGCCCACCTGATCCCACGAAAGCTGTGAAACAAACTGGGATTAGAT
ACCCCACTATG
>TCEG-F-0520 MiFish-U consensus 217 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCGCAAGTTGACAGACAACGGCGTAAAGAG
TGGTTAGGGGAATATGAAACTANAGCTGAACGACTTCGAGGCCGTTATACGCACTCGAAGGCAAGAAGCT
CCACTACGAAAGTGGCRTTATTCTATCCTGACCTCATGAAAGCTATGATACAAACTGGGATTAGATACCC
CACTATG
>TCEG-F-0521 MiFish-U consensus 221 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCTAATTGGTAGTACAACGGCGTAAAGG
GTGGTTAAGGAAGCAAAAATAAAGTCGGATGGCCCTTTGGTTGTCGTACGCTTCTAGATGCCCGAAGCTG
AGCATACGAAAGTAACTTTAAGAAAGCCCACCTGACCCCACGAAAGCTGTGAAACAAACTGGGATTAGAT
ACCCCACTATG
>TCEG-F-0522 MiFish-U consensus 219 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCTCAAGCTAATAGACACCGGCGTAAAGGG
TGGTTAGGAAAATTTTTTAAACTAAAGCCGAACGCCTTCAGAACTGTCATACGCATACGGAAGGCAAGAA
GCCCCACCACGAAAGTGGCTTTACTTATCCTAGCCCCACGAAAGCTGTGAAACAAACTGGGATTAGATAC
CCCACTATG
>TCEG-F-0523 MiFish-U consensus 217 bp
GTCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGAGGCCCAAGTCGACGGACAACGGCGTAAAGAG
TGGTTAGGAAGATATAACACTAAAGCCAAACGCCTTCGAGACTGTTATACGCACTCGAAGGCAAGAAGCA
CCTTTACGAAAGTGGCTTTATTTTCTCCTGACTCCACGAAAGCTACGATACAAACTGGGATTAGATACCC
CACTATG
>TCEG-F-0524 MiFish-U consensus 219 bp
GCCGGTAAAACTCGTGCCAGCCACCGCGGTTATACGAGGAGAATCAAGTTGACAGATTACGGCGTAAAGC
GTGGTTAAAGGAACACAAAACTAAAGCCAAATAACTTTCAAGGCTGCTATACGCTTCCGAAGGCACGAAG
CCCCACCACGAAAGTCGCTTTATCGTTTTCTGACCCCACGAAAGCTGTGACACAAACTGGGATTAGATAC
CCCACTATG
```
