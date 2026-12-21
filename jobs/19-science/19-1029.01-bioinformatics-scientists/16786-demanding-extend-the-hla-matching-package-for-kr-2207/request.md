**Kalorama Marrow & Cord Blood Registry, Washington, DC**
**#matching-software, Wednesday 14 October 2026**

**Olga Spencer, Director of Outcomes Research, 9:04 AM**
Good morning. I should like to ask you to prepare a release of our matching package, hlamatch, for study KR-2207. The present version (1.6.2) scores cord blood units out of six. The study needs adult donor pairs matched out of ten at high resolution, with direction of mismatch and DPB1 class. The protocol extract sets out the definitions.

**Olga Spencer, 9:07 AM**
There are 361 pairs, with typing reports from four laboratories going back to 2003. Please add a study command that takes the files as issued, assigns every pair to its analysis group, and selects the samples for our one repeat typing run in November. Please also run it on the full cohort.

**Emeka Jones, Biostatistics, 9:15 AM**
Good morning. My import reads the two output files by column name, so I would be grateful if they followed the data dictionary exactly. I shall not be reviewing individual typings. The groups go into the analysis as you deliver them.

**Kenneth Perkins, Cord Blood Search Services, 9:22 AM**
May I add one condition. My coordinators rely on the nightly `cord` search for patients who are waiting now. Its output must be the same after this release as before it, byte for byte.

**Olga Spencer, 9:31 AM**
Agreed. To confirm, please let me have the following by Friday, 23 October:

1. `hlamatch-1.7.0.zip`: the complete package, with source, reference data, tests, and an updated README and changelog. Dakota Payne will maintain it after you, and should be able to unpack it and reproduce the two files below with one command.
2. `pair_match.csv`: one row for each pair.
3. `retype_list.csv`: the samples to send to Rock Creek.
4. `release_note.docx`: no more than two pages, addressed to me and copied to Emeka and Kenneth. Please give the number of pairs in each group, what the repeat typing will and will not settle, how you handled anything the protocol leaves open, and whatever any of us needs to decide or act upon.

**Olga Spencer, 9:33 AM**
The package should continue to run on the standard library alone, as the server has nothing else installed. The files are attached. I shall be traveling until the 23rd, so please use your own judgment where you need to, and tell me in the note what you decided. Thank you.

*Attached: hlamatch-1.6.2.zip, KR-2207_protocol_v2.1_extract.docx, KR-2207_data_dictionary.xlsx, LL-31_lab_reporting_conventions_rev4.pdf, typing_reports.csv, pairs.csv, dna_inventory.csv, hla_p_groups.txt, dpb1_tce_groups.csv*
