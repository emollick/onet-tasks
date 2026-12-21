Maxine,

PS-031 v1.0 is ready for you and Dr. Ward to review and sign. It's an 18-page Word document on CWR-FRM-012. The approval lines are blank, and I dated it May 14.

**Numbers Andre should get** (May 8 extract, April 30 cutoff): **615 records, 15 subjects, from 152 image sets.**

| Test | Records |
|---|---|
| CST, TMV, IRF, SRF, EZINT | 105 each |
| DRSSLV, DRSSTP | 43 each |
| OCTALL | 3 |
| CFPALL | 1 |

I worked the file out twice, in two separate ways, and the results matched exactly. It also passes all of Tidemark's own checks. The test section has 30 worked sets from the extract, 17 made-up cases for what the extract doesn't cover, a change list test and a failure test. The failure test has seven planted faults, and the program must report them all in one run and write no file.

**Please check these when you sign.** The source documents don't cover them, so I decided:
- **Adjudicator calls a set ungradable when both readers could grade it:** the charter has no rule for this, so the program stops. This one is for Dr. Ward.
- **Change list:** records are matched by accession number, following resubmissions to the new set, because visit numbers can change from month to month.
- **First production file:** whoever runs the program has to say it is the first. Otherwise a missing last-month file stops the run.
- **Two scheduled visits on the same day:** an unscheduled visit that follows takes the higher visit number.
- **Program name:** I called it `hvo201_oe_transfer.py`.

**Two open items, both needed by May 29.** Neither holds up Andre's start:
1. Fatima needs to say how to number unscheduled images taken before a subject's first scheduled visit. The extract has none. Until she answers, the program stops if it finds one.
2. Andre needs to set up the GradeTrack login so that Cheyenne and Cynthia can run the program.

The real test file may have fewer than 615 records, because sets reopened or resubmitted since May 8 drop out. Any difference should be explained set by set before upload.

The file is in output/:
- PS-031_v1.0_HVO-214-201_OE_Transfer_Program_Specification.docx
