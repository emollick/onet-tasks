# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPCL\_HBB\_sites101-104-107\_joint.vcf

[Open the file](inputs/CPCL_HBB_sites101-104-107_joint.vcf) · VCF file, 20 KB

```
##fileformat=VCFv4.2
##fileDate=20260911
##source=CPCL-HBBamp pipeline 3.8.1 (joint call, read-backed phasing)
##reference=file:///refs/human_g1k_v37.fasta
##contig=<ID=11,length=135006516,assembly=b37>
##commandline="hbbamp call --panel HBB_LR_2amp --region 11:5246650-5248450 --joint"
##FILTER=<ID=PASS,Description="All filters passed">
##INFO=<ID=AC,Number=A,Type=Integer,Description="Allele count in genotypes">
##INFO=<ID=AN,Number=1,Type=Integer,Description="Total alleles">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
##FORMAT=<ID=AD,Number=R,Type=Integer,Description="Allelic depths">
##FORMAT=<ID=DP,Number=1,Type=Integer,Description="Read depth">
##FORMAT=<ID=GQ,Number=1,Type=Integer,Description="Genotype quality">
##FORMAT=<ID=PS,Number=1,Type=Integer,Description="Phase set">
##CPCL_note=HBB amplicon assay. Copy number and large deletions are not assessed by this method.
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	101-001	101-002	101-003	101-004	101-005	101-006	101-007	101-008	101-009	101-010	101-011	101-012	101-013	104-001	104-002	104-003	104-004	104-005	104-006	104-007	104-008	104-009	104-010	107-001	107-002	107-003	107-004	107-005	107-006	107-007	107-008	107-009	107-010
11	5246718	.	A	G	7493	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:843,0:844:99:.	0/0:421,0:422:99:.	0/0:545,0:547:99:.	0/0:964,0:966:99:.	0/0:873,0:874:99:.	0/0:326,0:326:99:.	0/0:752,0:753:99:.	0/0:353,0:353:99:.	0/1:260,286:546:99:.	0/0:794,0:796:99:.	0/0:393,0:395:99:.	0/0:925,0:926:99:.	0/0:566,0:567:99:.	0/0:403,0:405:99:.	0/0:512,0:513:99:.	0/0:677,0:677:99:.	0/0:908,0:909:99:.	0/0:795,0:795:99:.	0/0:390,0:391:99:.	0/0:514,0:514:99:.	0/0:689,0:690:99:.	0/0:734,0:734:99:.	0/0:361,0:363:99:.	0/0:683,0:683:99:.	0/0:971,0:972:99:.	0/0:735,0:737:99:.	0/0:420,0:420:99:.	0/0:874,0:874:99:.	0/0:779,0:781:99:.	0/0:753,0:754:99:.	0/0:563,0:563:99:.	0/0:750,0:752:99:.	0/0:337,0:339:99:.
11	5246908	.	C	G,T	5320	PASS	AC=1,2;AN=66	GT:AD:DP:GQ:PS	0/0:325,0,0:325:99:.	0/0:589,0,0:591:99:.	0/0:775,0,0:775:99:.	0/0:472,0,0:474:99:.	0/0:669,0,0:671:99:.	0/0:408,0,0:410:99:.	0/0:418,0,0:420:99:.	0/0:809,0,0:809:99:.	0/0:771,0,0:771:99:.	0/0:607,0,0:608:99:.	0/0:610,0,0:612:99:.	1|0:194,202,0:396:99:5246908	0/0:971,0,0:973:99:.	0/0:457,0,0:457:99:.	2|0:299,0,282:581:99:5246908	0|2:164,0,173:337:99:5246908	0/0:336,0,0:338:99:.	0/0:324,0,0:324:99:.	0/0:756,0,0:756:99:.	0/0:342,0,0:344:99:.	0/0:472,0,0:472:99:.	0/0:960,0,0:960:99:.	0/0:856,0,0:858:99:.	0/0:315,0,0:316:99:.	0/0:833,0,0:835:99:.	0/0:767,0,0:768:99:.	0/0:836,0,0:838:99:.	0/0:963,0,0:964:99:.	0/0:612,0,0:613:99:.	0/0:317,0,0:319:99:.	0/0:582,0,0:584:99:.	0/0:546,0,0:546:99:.	0/0:842,0,0:843:99:.
11	5247141	.	G	A	8795	PASS	AC=38;AN=66	GT:AD:DP:GQ:PS	1/1:0,606:607:99:.	1/1:0,442:442:99:.	1/1:0,728:729:99:.	0/1:241,294:535:99:.	1/1:0,373:373:99:.	0/1:418,475:893:99:.	1/1:0,342:344:99:.	0/1:341,360:701:99:.	1/1:0,805:807:99:.	1/1:0,830:831:99:.	1/1:0,596:598:99:.	0|1:425,514:939:99:5246908	0/1:201,225:426:99:.	1/1:0,653:655:99:.	0|1:485,404:889:99:5246908	1|0:362,327:689:99:5246908	1/1:0,319:321:99:.	1/1:0,444:444:99:.	1/1:0,905:905:99:.	0/1:249,205:454:99:.	0/1:311,335:646:99:.	0/1:228,246:474:99:.	1/1:0,577:578:99:.	0/1:356,434:790:99:.	0/0:846,0:847:99:.	0/0:453,0:454:99:.	0/0:770,0:772:99:.	0/0:440,0:442:99:.	0/0:507,0:509:99:.	0/0:780,0:780:99:.	0/1:226,223:449:99:.	0/0:380,0:380:99:.	0/0:499,0:499:99:.
11	5247153	.	G	A	8936	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:762,0:762:99:.	0/0:849,0:849:99:.	0/0:725,0:726:99:.	0/0:807,0:807:99:.	0/0:738,0:738:99:.	0/0:798,0:798:99:.	0/0:870,0:870:99:.	0/0:975,0:977:99:.	0/0:846,0:847:99:.	0/0:549,0:550:99:.	0/0:821,0:823:99:.	0/0:617,0:617:99:.	0/0:783,0:784:99:.	0/0:653,0:655:99:.	0/0:688,0:690:99:.	0/0:719,0:721:99:.	0/0:684,0:686:99:.	0/0:637,0:638:99:.	0/0:635,0:635:99:.	0/0:783,0:784:99:.	0/0:565,0:565:99:.	0/0:339,0:339:99:.	0/0:709,0:711:99:.	0/0:411,0:413:99:.	0/0:575,0:577:99:.	0/1:399,345:744:99:.	0/0:740,0:742:99:.	0/0:432,0:432:99:.	0/0:438,0:440:99:.	0/0:442,0:444:99:.	0/0:361,0:363:99:.	0/0:479,0:481:99:.	0/0:585,0:587:99:.
11	5247726	.	G	A	4660	PASS	AC=10;AN=66	GT:AD:DP:GQ:PS	0/0:731,0:732:99:.	0/0:817,0:817:99:.	0/0:569,0:570:99:.	1|0:341,410:751:99:5247726	0/0:742,0:743:99:.	0/0:682,0:683:99:.	0/0:485,0:485:99:.	0/0:484,0:484:99:.	0/0:920,0:922:99:.	0/0:961,0:962:99:.	0/0:416,0:418:99:.	0/0:355,0:355:99:.	0/0:889,0:889:99:.	0/0:389,0:391:99:.	1|0:313,322:635:99:5247726	0|1:200,233:433:99:5247726	0/0:920,0:921:99:.	0/0:594,0:594:99:.	0/0:925,0:925:99:.	0/0:653,0:655:99:.	1|0:302,365:667:99:5247726	1|0:445,367:812:99:5247726	0/0:836,0:837:99:.	0/0:647,0:649:99:.	0/0:355,0:355:99:.	1|0:343,347:690:99:5247726	0/1:292,285:577:99:.	0/1:221,224:445:99:.	0/1:458,449:907:99:.	0|1:337,278:615:99:5247726	0/0:638,0:639:99:.	0/0:712,0:714:99:.	0/0:681,0:681:99:.
11	5247733	.	A	C	8597	PASS	AC=45;AN=66	GT:AD:DP:GQ:PS	1/1:0,658:658:99:.	1/1:0,653:655:99:.	1/1:0,351:351:99:.	0|1:351,371:722:99:5247726	1/1:0,722:722:99:.	1/1:0,403:405:99:.	1/1:0,444:446:99:.	1/1:0,576:578:99:.	1/1:0,333:333:99:.	1/1:0,379:379:99:.	1/1:0,642:642:99:.	0|1:441,450:891:99:5247733	1|0:212,195:407:99:5247733	1/1:0,942:942:99:.	0|1:312,281:593:99:5247726	1|0:451,417:868:99:5247726	1/1:0,801:802:99:.	1/1:0,338:338:99:.	1/1:0,429:429:99:.	1/1:0,940:940:99:.	0|1:262,310:572:99:5247726	0|1:512,427:939:99:5247726	1/1:0,350:351:99:.	1|0:173,184:357:99:5247733	0/0:389,0:391:99:.	0|1:324,363:687:99:5247726	0/0:611,0:613:99:.	0/0:889,0:891:99:.	0/0:661,0:662:99:.	1|0:236,204:440:99:5247726	1|0:335,351:686:99:5247733	1/1:0,684:685:99:.	0/0:891,0:891:99:.
11	5247791	.	C	G	4851	PASS	AC=45;AN=66	GT:AD:DP:GQ:PS	1/1:0,975:975:99:.	1/1:0,844:844:99:.	1/1:0,545:546:99:.	0|1:284,336:620:99:5247726	1/1:0,349:351:99:.	1/1:0,701:701:99:.	1/1:0,819:821:99:.	1/1:0,811:811:99:.	1/1:0,950:951:99:.	1/1:0,514:515:99:.	1/1:0,551:551:99:.	0|1:287,263:550:99:5247733	1|0:168,151:319:99:5247733	1/1:0,916:918:99:.	0|1:407,335:742:99:5247726	1|0:341,362:703:99:5247726	1/1:0,366:366:99:.	1/1:0,809:809:99:.	1/1:0,538:539:99:.	1/1:0,419:420:99:.	0|1:292,351:643:99:5247726	0|1:320,341:661:99:5247726	1/1:0,589:589:99:.	1|0:358,317:675:99:5247733	0/0:442,0:442:99:.	0|1:253,212:465:99:5247726	0/0:313,0:314:99:.	0/0:449,0:451:99:.	0/0:410,0:411:99:.	1|0:347,353:700:99:5247726	1|0:306,343:649:99:5247733	1/1:0,602:604:99:.	0/0:722,0:724:99:.
11	5247806	.	C	T	5937	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:877,0:879:99:.	0/0:751,0:752:99:.	0/0:366,0:368:99:.	0/0:328,0:330:99:.	0/0:874,0:874:99:.	0/0:850,0:852:99:.	0/0:527,0:529:99:.	0/0:572,0:573:99:.	0/0:844,0:845:99:.	0/0:521,0:523:99:.	0/1:384,447:831:99:.	0/0:385,0:387:99:.	0/0:691,0:692:99:.	0/0:332,0:332:99:.	0/0:766,0:768:99:.	0/0:947,0:948:99:.	0/0:617,0:618:99:.	0/0:716,0:716:99:.	0/0:717,0:718:99:.	0/0:889,0:891:99:.	0/0:428,0:430:99:.	0/0:761,0:762:99:.	0/0:942,0:942:99:.	0/0:371,0:371:99:.	0/0:413,0:413:99:.	0/0:346,0:347:99:.	0/0:787,0:788:99:.	0/0:775,0:776:99:.	0/0:919,0:919:99:.	0/0:502,0:504:99:.	0/0:486,0:487:99:.	0/0:843,0:845:99:.	0/0:750,0:752:99:.
11	5247834	.	C	CT	7764	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:803,0:805:99:.	0/0:697,0:699:99:.	0/0:942,0:942:99:.	0/0:543,0:544:99:.	0/0:822,0:824:99:.	0/0:543,0:543:99:.	0/0:392,0:392:99:.	0/0:973,0:975:99:.	0/0:546,0:548:99:.	0/0:409,0:411:99:.	0/0:370,0:372:99:.	0/0:475,0:475:99:.	0/0:593,0:594:99:.	0/0:528,0:530:99:.	0/0:417,0:418:99:.	0/0:951,0:953:99:.	0/0:446,0:446:99:.	0/0:734,0:736:99:.	0/0:484,0:486:99:.	0/0:601,0:601:99:.	0/0:835,0:836:99:.	0/0:744,0:745:99:.	0/0:582,0:584:99:.	0/0:551,0:553:99:.	0/0:557,0:558:99:.	0/0:974,0:976:99:.	0/0:559,0:561:99:.	0/0:702,0:703:99:.	0/0:633,0:635:99:.	0/0:742,0:743:99:.	0/0:400,0:401:99:.	0/1:200,164:364:99:.	0/0:684,0:685:99:.
11	5247902	.	C	T	7123	PASS	AC=2;AN=66	GT:AD:DP:GQ:PS	0/0:498,0:500:99:.	0/0:716,0:716:99:.	0/0:617,0:618:99:.	0/0:829,0:830:99:.	0/0:742,0:742:99:.	0/0:381,0:381:99:.	0/0:667,0:667:99:.	0/0:460,0:462:99:.	0/0:561,0:562:99:.	0/0:748,0:748:99:.	0/0:812,0:813:99:.	0/0:971,0:971:99:.	0/0:977,0:979:99:.	0/0:335,0:335:99:.	0/0:934,0:934:99:.	0/0:959,0:960:99:.	0/1:341,391:732:99:.	0/0:694,0:695:99:.	0/0:883,0:883:99:.	0/0:530,0:530:99:.	0/0:706,0:708:99:.	0/0:970,0:970:99:.	0/1:249,301:550:99:.	0/0:792,0:794:99:.	0/0:766,0:768:99:.	0/0:543,0:544:99:.	0/0:751,0:753:99:.	0/0:485,0:485:99:.	0/0:790,0:792:99:.	0/0:336,0:336:99:.	0/0:967,0:968:99:.	0/0:909,0:911:99:.	0/0:454,0:455:99:.
11	5247992	.	CAAAG	C	5614	PASS	AC=2;AN=66	GT:AD:DP:GQ:PS	0/0:341,0:343:99:.	0/0:514,0:514:99:.	0/0:405,0:406:99:.	0/0:319,0:319:99:.	0/0:525,0:527:99:.	0/0:799,0:800:99:.	0/0:488,0:489:99:.	0/0:347,0:348:99:.	0/0:884,0:886:99:.	0/0:552,0:552:99:.	0/0:871,0:873:99:.	0/0:978,0:979:99:.	0/0:726,0:726:99:.	0/0:785,0:787:99:.	0/0:764,0:766:99:.	0/0:436,0:436:99:.	0/0:381,0:381:99:.	0/0:865,0:865:99:.	0/0:356,0:356:99:.	0/0:727,0:727:99:.	0/0:813,0:814:99:.	0/0:503,0:503:99:.	0/0:386,0:386:99:.	0/0:940,0:940:99:.	0/0:885,0:887:99:.	0|1:405,446:851:99:5247726	0|1:271,247:518:99:5247992	0/0:728,0:728:99:.	0/0:352,0:353:99:.	0/0:336,0:337:99:.	0/0:618,0:619:99:.	0/0:329,0:331:99:.	0/0:509,0:510:99:.
11	5248004	.	G	A	4662	PASS	AC=4;AN=66	GT:AD:DP:GQ:PS	0/0:338,0:340:99:.	0/0:346,0:348:99:.	0/0:755,0:755:99:.	0/0:710,0:711:99:.	0/0:882,0:882:99:.	0/0:916,0:916:99:.	0/0:926,0:927:99:.	0/0:697,0:699:99:.	0/0:844,0:846:99:.	0/0:357,0:358:99:.	0/0:859,0:860:99:.	0/0:636,0:637:99:.	0/0:830,0:830:99:.	0/0:580,0:581:99:.	0/0:940,0:941:99:.	0/0:460,0:462:99:.	0/0:539,0:540:99:.	0/0:310,0:311:99:.	0/0:400,0:401:99:.	0/0:578,0:578:99:.	0/0:945,0:947:99:.	0/0:831,0:831:99:.	0/0:942,0:943:99:.	1|0:239,233:472:99:5247733	1/1:0,810:810:99:.	0/0:520,0:521:99:.	0/0:590,0:591:99:.	0/0:771,0:773:99:.	0/0:713,0:714:99:.	1|0:392,343:735:99:5247726	0/0:709,0:711:99:.	0/0:559,0:559:99:.	0/0:458,0:458:99:.
11	5248025	.	GCAGCCTAAGGGTGGGAAAATAGACC	G	2326	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:754,0:756:99:.	0/0:520,0:521:99:.	0/0:750,0:751:99:.	0/0:779,0:781:99:.	0/0:441,0:442:99:.	0/0:571,0:572:99:.	0/0:364,0:365:99:.	0/0:411,0:411:99:.	0/0:398,0:399:99:.	0/0:776,0:776:99:.	0/0:767,0:768:99:.	0/0:656,0:657:99:.	0/0:862,0:864:99:.	0/0:762,0:763:99:.	0/0:687,0:689:99:.	0/0:881,0:881:99:.	0/0:535,0:535:99:.	0/0:553,0:555:99:.	0/0:674,0:675:99:.	0/0:842,0:844:99:.	0/0:414,0:415:99:.	0/0:479,0:481:99:.	0/0:766,0:768:99:.	0/0:459,0:460:99:.	0/0:661,0:662:99:.	0/0:665,0:667:99:.	0/0:744,0:746:99:.	0/0:406,0:407:99:.	0/0:454,0:455:99:.	0/0:517,0:519:99:.	1|0:189,161:350:99:5247733	0/0:940,0:940:99:.	0/0:706,0:708:99:.
11	5248050	.	C	T	7967	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:705,0:705:99:.	0/0:746,0:746:99:.	0/0:386,0:386:99:.	0/0:836,0:837:99:.	0/0:432,0:434:99:.	0/0:739,0:740:99:.	0/0:346,0:347:99:.	0/0:804,0:804:99:.	0/0:477,0:477:99:.	0/0:389,0:390:99:.	0/0:707,0:707:99:.	0/0:538,0:540:99:.	0/0:317,0:319:99:.	0/0:360,0:362:99:.	0/0:312,0:313:99:.	0/0:915,0:917:99:.	0/0:493,0:493:99:.	0/0:966,0:966:99:.	0/0:606,0:607:99:.	0/0:959,0:959:99:.	0/0:417,0:419:99:.	0/0:375,0:376:99:.	0/0:792,0:792:99:.	0|1:440,481:921:99:5247733	0/0:973,0:974:99:.	0/0:918,0:919:99:.	0/0:867,0:868:99:.	0/0:550,0:551:99:.	0/0:426,0:427:99:.	0/0:722,0:722:99:.	0/0:587,0:589:99:.	0/0:827,0:829:99:.	0/0:339,0:341:99:.
11	5248154	.	A	G	6439	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:715,0:715:99:.	0/0:405,0:407:99:.	0/0:599,0:600:99:.	0/0:718,0:720:99:.	0/0:467,0:469:99:.	0/0:634,0:635:99:.	0/0:686,0:687:99:.	0/0:782,0:782:99:.	0/0:491,0:493:99:.	0/0:867,0:867:99:.	0/0:598,0:599:99:.	0/0:337,0:337:99:.	0/0:810,0:810:99:.	0/0:956,0:958:99:.	0/0:903,0:904:99:.	0/0:584,0:585:99:.	0/0:629,0:630:99:.	0/0:395,0:397:99:.	0/0:361,0:363:99:.	0/0:501,0:502:99:.	1|0:375,389:764:99:5248154	0/0:616,0:616:99:.	0/0:505,0:505:99:.	0/0:510,0:511:99:.	0/0:654,0:656:99:.	0/0:346,0:348:99:.	0/0:679,0:680:99:.	0/0:891,0:892:99:.	0/0:833,0:833:99:.	0/0:420,0:421:99:.	0/0:716,0:717:99:.	0/0:450,0:451:99:.	0/0:399,0:399:99:.
11	5248155	.	C	G	8688	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:435,0:436:99:.	0/0:465,0:467:99:.	0/0:632,0:634:99:.	0/0:912,0:912:99:.	0/0:325,0:327:99:.	0/0:426,0:428:99:.	0/0:492,0:492:99:.	0/0:791,0:792:99:.	0/0:441,0:441:99:.	0/0:737,0:737:99:.	0/0:652,0:654:99:.	0/0:560,0:560:99:.	0/0:787,0:787:99:.	0/0:409,0:409:99:.	0/0:342,0:342:99:.	0/0:590,0:592:99:.	0/0:649,0:651:99:.	0/0:546,0:547:99:.	0/0:545,0:547:99:.	0/0:611,0:612:99:.	0/0:810,0:812:99:.	0/0:422,0:423:99:.	0/0:671,0:671:99:.	0/0:367,0:368:99:.	0/0:783,0:784:99:.	0/0:529,0:529:99:.	0/0:903,0:904:99:.	0|1:207,197:404:99:5248155	0/0:696,0:698:99:.	0/0:316,0:317:99:.	0/0:710,0:711:99:.	0/0:753,0:753:99:.	0/0:537,0:538:99:.
11	5248159	.	C	A	7099	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:418,0:419:99:.	0/0:909,0:910:99:.	0/0:606,0:607:99:.	0/0:738,0:740:99:.	0/0:666,0:666:99:.	0/0:774,0:775:99:.	0/0:910,0:912:99:.	0/0:862,0:863:99:.	0/0:651,0:651:99:.	0/0:495,0:497:99:.	0/0:540,0:541:99:.	0/0:718,0:719:99:.	0/0:342,0:342:99:.	0/0:394,0:394:99:.	0/0:827,0:829:99:.	0/0:611,0:611:99:.	0/0:656,0:658:99:.	0/0:643,0:643:99:.	0/0:851,0:852:99:.	0/0:578,0:578:99:.	0/0:345,0:345:99:.	0/0:618,0:620:99:.	0/0:952,0:952:99:.	0/0:608,0:609:99:.	0/0:619,0:619:99:.	0/0:446,0:447:99:.	0/0:880,0:880:99:.	0/0:337,0:337:99:.	0/0:426,0:427:99:.	0/0:942,0:944:99:.	0|1:183,162:345:99:5247733	0/0:426,0:426:99:.	0/0:400,0:400:99:.
11	5248173	.	C	T	9461	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:626,0:626:99:.	0/0:926,0:928:99:.	0/0:338,0:339:99:.	0/0:900,0:901:99:.	0/0:963,0:963:99:.	0/0:975,0:975:99:.	0/0:879,0:879:99:.	0/0:681,0:681:99:.	0/0:787,0:788:99:.	0/0:930,0:931:99:.	0/0:456,0:457:99:.	0/0:537,0:539:99:.	0/0:448,0:449:99:.	0/0:376,0:378:99:.	0/0:719,0:720:99:.	0/0:783,0:785:99:.	0/0:820,0:821:99:.	0/0:839,0:840:99:.	0/0:489,0:490:99:.	0/0:835,0:836:99:.	0/0:709,0:711:99:.	0/0:361,0:363:99:.	0/0:877,0:878:99:.	0/0:713,0:715:99:.	0/0:434,0:434:99:.	0/0:403,0:404:99:.	1|0:172,180:352:99:5247992	0/0:719,0:720:99:.	0/0:567,0:568:99:.	0/0:582,0:584:99:.	0/0:706,0:707:99:.	0/0:678,0:680:99:.	0/0:561,0:561:99:.
11	5248200	.	T	A	8413	PASS	AC=2;AN=66	GT:AD:DP:GQ:PS	0/0:957,0:959:99:.	0/0:893,0:895:99:.	0/0:979,0:980:99:.	0/0:757,0:757:99:.	0/0:708,0:708:99:.	0/0:457,0:457:99:.	0/0:954,0:954:99:.	0/0:918,0:919:99:.	0/0:706,0:707:99:.	0/0:666,0:666:99:.	0/0:536,0:538:99:.	0/0:839,0:841:99:.	0/0:842,0:844:99:.	0/0:551,0:552:99:.	0/0:371,0:371:99:.	0/0:540,0:540:99:.	0/0:611,0:613:99:.	0/0:913,0:913:99:.	0/0:469,0:471:99:.	0/0:974,0:976:99:.	0/0:604,0:604:99:.	0/0:359,0:360:99:.	0/0:639,0:640:99:.	0/0:537,0:538:99:.	0/0:331,0:333:99:.	0/0:680,0:680:99:.	0/0:431,0:432:99:.	0/0:639,0:641:99:.	0/0:804,0:805:99:.	0/0:431,0:431:99:.	0/0:648,0:650:99:.	0/0:580,0:581:99:.	1/1:0,330:330:99:.
11	5248224	.	A	AC	8742	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:786,0:786:99:.	0/0:466,0:466:99:.	0/0:676,0:676:99:.	0/0:316,0:318:99:.	0/0:967,0:967:99:.	0/0:616,0:616:99:.	0/0:692,0:693:99:.	0/0:717,0:718:99:.	0/0:476,0:478:99:.	0/0:642,0:643:99:.	0/0:435,0:435:99:.	0/0:481,0:483:99:.	0/0:356,0:356:99:.	0/0:586,0:587:99:.	0/0:605,0:607:99:.	0/0:408,0:410:99:.	0/0:737,0:738:99:.	0/0:827,0:829:99:.	0/0:627,0:628:99:.	0/0:483,0:485:99:.	0/0:903,0:903:99:.	0/0:909,0:911:99:.	0/0:585,0:587:99:.	0/0:550,0:550:99:.	0/0:724,0:725:99:.	0/0:337,0:338:99:.	0/0:658,0:660:99:.	1|0:380,368:748:99:5248155	0/0:509,0:510:99:.	0/0:577,0:579:99:.	0/0:809,0:811:99:.	0/0:375,0:377:99:.	0/0:747,0:748:99:.
11	5248225	.	CTT	C	7689	PASS	AC=2;AN=66	GT:AD:DP:GQ:PS	0/0:865,0:866:99:.	0/0:618,0:619:99:.	0/0:515,0:517:99:.	0/0:365,0:365:99:.	0/0:941,0:943:99:.	0/0:317,0:317:99:.	0/0:505,0:506:99:.	0/0:850,0:851:99:.	0/0:681,0:683:99:.	0/0:702,0:704:99:.	0/0:459,0:461:99:.	0/0:565,0:565:99:.	0/0:522,0:523:99:.	0/0:649,0:651:99:.	0/0:432,0:433:99:.	0/0:916,0:917:99:.	0/0:595,0:596:99:.	0/0:668,0:669:99:.	0/0:568,0:568:99:.	0/0:624,0:624:99:.	0/0:412,0:414:99:.	1|0:166,149:315:99:5248225	0/0:521,0:521:99:.	0/0:476,0:478:99:.	0/0:899,0:901:99:.	0/0:902,0:903:99:.	0/0:568,0:570:99:.	0/0:445,0:446:99:.	1|0:475,435:910:99:5248225	0/0:388,0:388:99:.	0/0:756,0:756:99:.	0/0:971,0:973:99:.	0/0:422,0:422:99:.
11	5248231	.	CTC	CAC,CTT,CC	5127	PASS	AC=31,1,1;AN=66	GT:AD:DP:GQ:PS	1/1:0,713,0,0:713:99:.	1/1:0,451,0,0:451:99:.	1/2:0,165,164,0:329:99:.	0|1:213,192,0,0:405:99:5248231	1/1:0,810,0,0:811:99:.	1/3:0,315,0,321:636:99:.	1/1:0,384,0,0:385:99:.	1|0:427,431,0,0:858:99:5248231	0/1:233,227,0,0:460:99:.	1/1:0,453,0,0:455:99:.	0/1:401,343,0,0:744:99:.	0|1:434,495,0,0:929:99:5248231	1|0:182,158,0,0:340:99:5248231	1/1:0,774,0,0:775:99:.	0|1:278,293,0,0:571:99:5248231	1|0:202,237,0,0:439:99:5248231	0/1:452,464,0,0:916:99:.	0/1:351,360,0,0:711:99:.	1/1:0,476,0,0:478:99:.	0/1:320,368,0,0:688:99:.	0|1:222,254,0,0:476:99:5248154	0|1:356,391,0,0:747:99:5248225	1/1:0,742,0,0:744:99:.	0/0:863,0,0,0:865:99:.	0/0:968,0,0,0:969:99:.	0/0:539,0,0,0:540:99:.	0/0:348,0,0,0:350:99:.	0/0:624,0,0,0:625:99:.	0/0:790,0,0,0:792:99:.	0/0:824,0,0,0:826:99:.	0/0:910,0,0,0:912:99:.	0/0:529,0,0,0:529:99:.	0/0:336,0,0,0:338:99:.
11	5248233	.	CAG	C	5731	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:439,0:441:99:.	0/0:855,0:855:99:.	0/0:797,0:797:99:.	0/0:611,0:611:99:.	0/0:838,0:839:99:.	0/0:401,0:403:99:.	0/0:636,0:638:99:.	0/0:490,0:491:99:.	0/0:770,0:771:99:.	0/0:636,0:638:99:.	0/0:667,0:668:99:.	0/0:441,0:443:99:.	0/0:618,0:618:99:.	0/0:719,0:720:99:.	0/0:579,0:580:99:.	0/0:776,0:778:99:.	0/0:515,0:517:99:.	0/0:912,0:912:99:.	0/0:722,0:722:99:.	0/0:609,0:611:99:.	0/0:344,0:346:99:.	0/0:798,0:799:99:.	0/0:559,0:559:99:.	0/0:346,0:348:99:.	0/0:588,0:589:99:.	0/0:410,0:410:99:.	0/0:877,0:878:99:.	0/0:637,0:638:99:.	0|1:295,263:558:99:5248225	0/0:370,0:370:99:.	0/0:459,0:460:99:.	0/0:627,0:628:99:.	0/0:935,0:936:99:.
11	5248243	.	A	G	2835	PASS	AC=45;AN=66	GT:AD:DP:GQ:PS	1/1:0,336:336:99:.	1/1:0,383:383:99:.	1/1:0,660:661:99:.	0|1:317,339:656:99:5248231	1/1:0,792:792:99:.	1/1:0,772:772:99:.	1/1:0,367:367:99:.	1/1:0,693:695:99:.	1/1:0,313:315:99:.	1/1:0,642:642:99:.	1/1:0,821:821:99:.	0|1:174,193:367:99:5248231	1|0:261,313:574:99:5248231	1/1:0,897:898:99:.	0|1:323,369:692:99:5248231	1|0:420,355:775:99:5248231	1/1:0,558:560:99:.	1/1:0,878:878:99:.	1/1:0,685:685:99:.	1/1:0,922:923:99:.	0|1:255,216:471:99:5248154	0|1:175,207:382:99:5248225	1/1:0,470:471:99:.	1|0:156,161:317:99:5247733	0/0:686,0:688:99:.	0|1:398,388:786:99:5247726	0/0:521,0:521:99:.	0/0:967,0:968:99:.	0/0:581,0:582:99:.	1|0:198,237:435:99:5247726	1|0:375,307:682:99:5247733	1/1:0,836:838:99:.	0/0:638,0:638:99:.
11	5248329	.	T	C	2234	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:832,0:834:99:.	0/0:734,0:735:99:.	0/0:370,0:372:99:.	0/0:533,0:534:99:.	0/0:347,0:349:99:.	0/0:895,0:895:99:.	0/0:945,0:945:99:.	0/0:622,0:624:99:.	0/0:910,0:911:99:.	0/0:754,0:756:99:.	0/0:858,0:859:99:.	0/0:714,0:716:99:.	0/0:773,0:774:99:.	0/0:318,0:319:99:.	0/0:312,0:312:99:.	0/0:875,0:876:99:.	0/0:846,0:846:99:.	0/0:704,0:706:99:.	0/0:967,0:968:99:.	0/0:611,0:613:99:.	0/0:905,0:905:99:.	0/0:454,0:456:99:.	0/0:543,0:545:99:.	0/0:607,0:609:99:.	0/0:845,0:846:99:.	0/0:441,0:442:99:.	0/0:475,0:477:99:.	0/0:500,0:502:99:.	0/0:702,0:703:99:.	0/0:319,0:321:99:.	0/0:532,0:532:99:.	0/1:289,270:559:99:.	0/0:666,0:666:99:.
11	5248330	.	T	C	7054	PASS	AC=1;AN=66	GT:AD:DP:GQ:PS	0/0:338,0:338:99:.	0/0:711,0:712:99:.	0/0:892,0:893:99:.	1|0:410,460:870:99:5248231	0/0:629,0:629:99:.	0/0:613,0:615:99:.	0/0:356,0:356:99:.	0/0:972,0:972:99:.	0/0:321,0:323:99:.	0/0:812,0:812:99:.	0/0:461,0:463:99:.	0/0:970,0:972:99:.	0/0:927,0:929:99:.	0/0:776,0:776:99:.	0/0:863,0:865:99:.	0/0:417,0:418:99:.	0/0:676,0:677:99:.	0/0:698,0:700:99:.	0/0:360,0:362:99:.	0/0:712,0:714:99:.	0/0:749,0:749:99:.	0/0:909,0:909:99:.	0/0:530,0:531:99:.	0/0:805,0:807:99:.	0/0:555,0:556:99:.	0/0:370,0:370:99:.	0/0:966,0:968:99:.	0/0:332,0:333:99:.	0/0:767,0:767:99:.	0/0:939,0:939:99:.	0/0:897,0:897:99:.	0/0:397,0:398:99:.	0/0:497,0:497:99:.

… (the rest is in the original file)
```

## GVR\_data\_entry\_manual\_v3.4.docx

[Open the file](inputs/GVR_data_entry_manual_v3.4.docx) · Word document, 38 KB

Calloway Pruitt Clinical Research · Registry Operations, Atlanta · GVR-DE-03, version 3.4, effective 2 February 2026 · Owner: Marilyn Gutierrez

#### 1. Scope

This manual covers entry of β-globin results into the Globin Variant Registry (GVR) with the four-tab load workbook, template v3. Load workbooks are imported without manual correction. What is in the workbook is what goes into the registry and, for stratified trials, into the randomisation system.

#### 2. Search before opening a record

The registry holds one record per distinct sequence change, however a laboratory described it. Use the existing ACTIVE registry_id wherever the change is already held. Records marked MERGED are closed; use the replacement. Open a NEW_VARIANT row only for a change that is not held. Number new rows N01, N02 and so on, and use that temp_id in SUBJECT_ALLELE. New records are opened for changes in the β-globin gene and its cluster only.

#### 3. Naming

- hgvs_c: current HGVS recommendations on NM_000518.5. Do not list deleted or duplicated bases.

- hgvs_p: predicted consequence, three-letter code, in parentheses. Use Ter for a stop. Use p.? where the consequence cannot be predicted.

- hgvs_g_grch38: current HGVS recommendations on NC_000011.10.

- chrom, pos_grch38, ref, alt: VCF convention, plus strand, left-aligned and parsimonious. Leave blank for complex alleles and for deletions known only from gap-PCR.

- legacy_name: the traditional name, if there is one.

#### 4. Class

| **Code**     | **Meaning**                                            |
|--------------|--------------------------------------------------------|
| B0           | No β-globin produced from the allele                   |
| BPLUS        | Reduced β-globin, normal sequence                      |
| DB0 / DBPLUS | δβ deletion or fusion with no / some β-like output     |
| HPFH         | Deletional hereditary persistence of fetal haemoglobin |
| STRUCT       | Structural variant, output not materially reduced      |
| STRUCT_BPLUS | Structural variant with reduced output                 |
| BENIGN       | No clinical effect; held for reference                 |

#### 5. Complex alleles

Two or more non-benign changes on the same chromosome form one allele. They are held as one complex record, named c.\[a;b\], and the subject is linked to that record and not to its parts. Open a new complex record if the combination is not held.

#### 6. SUBJECT_ALLELE

Enter exactly two rows per subject, one for each β-globin allele. Do not enter BENIGN changes. Anything else worth recording about the subject goes in the comment.

| **registry_id value** | **Use**                                                                                                         |
|-----------------------|-----------------------------------------------------------------------------------------------------------------|
| GVR-nnnnn or Nnn      | The allele carries this variant                                                                                 |
| WT                    | The evidence shows a normal β-globin allele                                                                     |
| UNK                   | An allele is present or inferred but its change is not identified, or the reports do not allow one to be chosen |

zygosity: HOM, two copies of the same allele; HET, one copy with a different second allele; HEMI, the opposite allele is missing at that position; UNDETERMINED.

basis: the strongest evidence that the two rows are on separate chromosomes. READ, read-backed phase; FAM, family study; HB, haemoglobin fractions; CLIN, clinical picture; REPORT, stated by the reporting laboratory only; UNK, not established.

#### 7. SUBJECT_STRATUM and FOLLOW_UP

Enter one SUBJECT_STRATUM row for every subject, using the trial protocol. Status is FINAL, PROVISIONAL or HOLD. Every subject that is PROVISIONAL or HOLD needs a FOLLOW_UP row stating the issue, the strata still possible, the action needed, who is to do it, and whether it needs a place on a central laboratory run.

## GVR\_load\_template\_v3.xlsx

[Open the file](inputs/GVR_load_template_v3.xlsx) · Excel workbook, 8 KB

**Sheet: NEW\_VARIANT**

| temp\_id | gene | hgvs\_c | hgvs\_p | hgvs\_g\_grch38 | chrom | pos\_grch38 | ref | alt | variant\_type | legacy\_name | common\_name | class | first\_subject | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: SUBJECT\_ALLELE**

| subject\_id | allele\_no | registry\_id | hgvs\_c\_or\_name | zygosity | basis | source\_file | comment |
|---|---|---|---|---|---|---|---|

**Sheet: SUBJECT\_STRATUM**

| subject\_id | cohort | genotype | stratum | status | comment |
|---|---|---|---|---|---|

**Sheet: FOLLOW\_UP**

| subject\_id | issue | strata\_still\_possible | action\_needed | who | lab\_slot |
|---|---|---|---|---|---|

**Sheet: LISTS**

| class | variant\_type | zygosity | basis | stratum | status | yes\_no |
|---|---|---|---|---|---|---|
| B0 | SNV | HOM | READ | T1 | FINAL | Y |
| BPLUS | DEL | HET | FAM | T2 | PROVISIONAL | N |
| DB0 | DUP | HEMI | HB | S1 | HOLD |   |
| DBPLUS | INS | UNDETERMINED | CLIN | S2 |   |   |
| HPFH | DELINS |   | REPORT | GI |   |   |
| STRUCT | COMPLEX |   | UNK | HOLD |   |   |
| STRUCT\_BPLUS |   |   |   |   |   |   |
| BENIGN |   |   |   |   |   |   |

## GVR\_variant\_master\_export\_2026-09-15.csv

[Open the file](inputs/GVR_variant_master_export_2026-09-15.csv) · CSV table, 9 KB

| registry\_id | status | gene | hgvs\_c | hgvs\_p | hgvs\_g\_grch38 | chrom | pos\_grch38 | ref | alt | legacy\_name | common\_name | class | subjects\_linked | created | curator |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GVR-00003 | MERGED | HBB | c.124\_127delTTCT |   |   | 11 |   |   |   | Cd 41/42 (-TTCT) |   |   | 0 | 2015-09-17 | legacy\_import |
| GVR-00004 | ACTIVE | HBB | c.20A&gt;T | p.(Glu7Val) | NC\_000011.10:g.5227002T&gt;A | 11 | 5227002 | T | A | Cd 6 (A&gt;T) | Hb S | STRUCT | 412 | 2021-06-07 | cur05 |
| GVR-00007 | ACTIVE | HBB | c.19G&gt;A | p.(Glu7Lys) | NC\_000011.10:g.5227003C&gt;T | 11 | 5227003 | C | T | Cd 6 (G&gt;A) | Hb C | STRUCT | 22 | 2020-02-10 | cur05 |
| GVR-00010 | ACTIVE | HBB | c.364G&gt;C | p.(Glu122Gln) | NC\_000011.10:g.5225678C&gt;G | 11 | 5225678 | C | G |   | Hb D-Punjab; Hb D-Los Angeles | STRUCT | 0 | 2019-09-21 | cur07 |
| GVR-00013 | ACTIVE | HBB | c.364G&gt;A | p.(Glu122Lys) | NC\_000011.10:g.5225678C&gt;T | 11 | 5225678 | C | T |   | Hb O-Arab | STRUCT | 3 | 2017-08-06 | cur11 |
| GVR-00014 | ACTIVE | HBB | c.79G&gt;A | p.(Glu27Lys) | NC\_000011.10:g.5226943C&gt;T | 11 | 5226943 | C | T | Cd 26 (G&gt;A) | Hb E | STRUCT\_BPLUS | 1 | 2019-06-11 | cur02 |
| GVR-00015 | ACTIVE | HBB | c.220G&gt;A | p.(Asp74Asn) | NC\_000011.10:g.5226672C&gt;T | 11 | 5226672 | C | T |   | Hb Korle-Bu | STRUCT | 22 | 2025-05-18 | cur05 |
| GVR-00016 | ACTIVE | HBB | c.2T&gt;G | p.(Met1?) | NC\_000011.10:g.5227020A&gt;C | 11 | 5227020 | A | C |   |   | B0 | 1 | 2020-04-03 | cur05 |
| GVR-00018 | ACTIVE | HBB cluster |   |   | \~85 kb deletion, 5' breakpoint 3' of HBG1 | 11 |   |   |   |   | HPFH-1 (Black) | HPFH | 1 | 2025-08-20 | cur02 |
| GVR-00019 | ACTIVE | HBB | c.93-1G&gt;C | p.? | NC\_000011.10:g.5226800C&gt;G | 11 | 5226800 | C | G |   |   | B0 | 1 | 2020-12-11 | cur02 |
| GVR-00021 | ACTIVE | HBB | c.92+1G&gt;A | p.? | NC\_000011.10:g.5226929C&gt;T | 11 | 5226929 | C | T | IVS-I-1 (G&gt;A) |   | B0 | 1 | 2024-02-26 | cur07 |
| GVR-00022 | ACTIVE | HBB | c.92+5G&gt;T | p.? | NC\_000011.10:g.5226925C&gt;A | 11 | 5226925 | C | A |   |   | BPLUS | 1 | 2024-11-25 | cur07 |
| GVR-00025 | ACTIVE | HBB | c.82G&gt;T | p.(Ala28Ser) | NC\_000011.10:g.5226940C&gt;A | 11 | 5226940 | C | A | Cd 27 (G&gt;T) | Hb Knossos | STRUCT\_BPLUS | 14 | 2025-01-27 | cur05 |
| GVR-00026 | ACTIVE | HBB | c.113G&gt;A | p.(Trp38Ter) | NC\_000011.10:g.5226779C&gt;T | 11 | 5226779 | C | T | Cd 37 (G&gt;A) |   | B0 | 14 | 2020-10-16 | cur05 |
| GVR-00027 | ACTIVE | HBB | c.295G&gt;A | p.(Val99Met) | NC\_000011.10:g.5226597C&gt;T | 11 | 5226597 | C | T |   | Hb Koln | STRUCT | 0 | 2023-01-02 | cur11 |
| GVR-00029 | ACTIVE | HBB | c.316-197C&gt;T | p.? | NC\_000011.10:g.5225923G&gt;A | 11 | 5225923 | G | A |   |   | BPLUS | 14 | 2017-12-12 | cur02 |
| GVR-00030 | ACTIVE | HBB | c.316-106C&gt;G | p.? | NC\_000011.10:g.5225832G&gt;C | 11 | 5225832 | G | C |   |   | BPLUS | 22 | 2021-09-19 | cur02 |
| GVR-00031 | ACTIVE | HBB | c.-137C&gt;T | p.? | NC\_000011.10:g.5227158G&gt;A | 11 | 5227158 | G | A |   |   | BPLUS | 1 | 2024-12-21 | cur05 |
| GVR-00032 | ACTIVE | HBB | c.130G&gt;T | p.(Glu44Ter) | NC\_000011.10:g.5226762C&gt;A | 11 | 5226762 | C | A |   |   | B0 | 0 | 2021-09-03 | cur11 |
| GVR-00035 | ACTIVE | HBB | c.316-7C&gt;G | p.? | NC\_000011.10:g.5225733G&gt;C | 11 | 5225733 | G | C |   |   | BPLUS | 0 | 2022-07-19 | cur02 |
| GVR-00037 | ACTIVE | HBB | c.-137C&gt;G | p.? | NC\_000011.10:g.5227158G&gt;C | 11 | 5227158 | G | C |   |   | BPLUS | 0 | 2024-03-25 | cur02 |
| GVR-00038 | ACTIVE | HBB | c.118C&gt;T | p.(Gln40Ter) | NC\_000011.10:g.5226774G&gt;A | 11 | 5226774 | G | A | Cd 39 (C&gt;T) |   | B0 | 22 | 2020-02-22 | cur02 |
| GVR-00039 | ACTIVE | HBD | c.49G&gt;C | p.(Gly17Arg) |   | 11 |   |   |   |   | Hb A2' (Hb B2) | NON\_BETA | 2 | 2023-08-04 | cur05 |
| GVR-00040 | MERGED | HBB | c.27\_28insG |   |   | 11 |   |   |   | Cd 8/9 (+G) |   |   | 0 | 2016-07-16 | legacy\_import |
| GVR-00041 | ACTIVE | HBB | c.-78A&gt;G | p.? | NC\_000011.10:g.5227099T&gt;C | 11 | 5227099 | T | C |   |   | BPLUS | 1 | 2021-04-25 | cur05 |
| GVR-00044 | ACTIVE | HBB | c.9T&gt;C | p.(His3=) | NC\_000011.10:g.5227013A&gt;G | 11 | 5227013 | A | G |   |   | BENIGN | 0 | 2019-03-01 | cur05 |
| GVR-00047 | ACTIVE | HBB | c.380T&gt;G | p.(Val127Gly) | NC\_000011.10:g.5225662A&gt;C | 11 | 5225662 | A | C |   | Hb Dhonburi; Hb Neapolis | STRUCT\_BPLUS | 14 | 2025-07-19 | cur11 |
| GVR-00048 | ACTIVE | HBB | c.-29G&gt;A | p.? | NC\_000011.10:g.5227050C&gt;T | 11 | 5227050 | C | T |   |   | BPLUS | 1 | 2025-05-20 | cur11 |
| GVR-00050 | ACTIVE | HBB | c.263C&gt;A | p.(Thr88Lys) | NC\_000011.10:g.5226629G&gt;T | 11 | 5226629 | G | T |   | Hb D-Ibadan | STRUCT | 5 | 2023-05-18 | cur07 |
| GVR-00051 | ACTIVE | HBB | c.-151C&gt;T | p.? | NC\_000011.10:g.5227172G&gt;A | 11 | 5227172 | G | A |   |   | BPLUS | 22 | 2024-04-01 | cur02 |
| GVR-00052 | ACTIVE | HBB | c.1A&gt;G | p.(Met1?) | NC\_000011.10:g.5227021T&gt;C | 11 | 5227021 | T | C |   |   | B0 | 2 | 2017-01-24 | cur02 |
| GVR-00053 | ACTIVE | HBB | c.92G&gt;C | p.(Arg31Thr) | NC\_000011.10:g.5226930C&gt;G | 11 | 5226930 | C | G |   | Hb Monroe | B0 | 3 | 2018-11-04 | cur02 |
| GVR-00054 | ACTIVE | HBB | c.-79A&gt;G | p.? | NC\_000011.10:g.5227100T&gt;C | 11 | 5227100 | T | C | -29 (A&gt;G) |   | BPLUS | 14 | 2023-03-04 | cur07 |
| GVR-00055 | ACTIVE | HBB | c.315+81C&gt;T | p.? | NC\_000011.10:g.5226496G&gt;A | 11 | 5226496 | G | A |   |   | BENIGN | 14 | 2024-08-18 | cur05 |
| GVR-00057 | ACTIVE | HBB | c.-138C&gt;T | p.? | NC\_000011.10:g.5227159G&gt;A | 11 | 5227159 | G | A |   |   | BPLUS | 1 | 2023-05-10 | cur07 |
| GVR-00059 | ACTIVE | HBB | c.92+6T&gt;C | p.? | NC\_000011.10:g.5226924A&gt;G | 11 | 5226924 | A | G |   |   | BPLUS | 5 | 2022-04-25 | cur07 |
| GVR-00060 | ACTIVE | HBB cluster |   |   | \~13.4 kb deletion, HBD intron 2 to 3' of HBB | 11 |   |   |   |   | Sicilian (db)0-thal | DB0 | 14 | 2024-12-25 | cur11 |
| GVR-00061 | ACTIVE | HBB | c.92+5G&gt;C | p.? | NC\_000011.10:g.5226925C&gt;G | 11 | 5226925 | C | G | IVS-I-5 (G&gt;C) |   | BPLUS | 5 | 2021-07-24 | cur02 |
| GVR-00063 | ACTIVE | HBB | c.315+2T&gt;C | p.? | NC\_000011.10:g.5226575A&gt;G | 11 | 5226575 | A | G |   |   | B0 | 2 | 2021-11-04 | cur05 |
| GVR-00065 | ACTIVE | HBB | c.93-3T&gt;G | p.? | NC\_000011.10:g.5226802A&gt;C | 11 | 5226802 | A | C |   |   | BPLUS | 3 | 2022-12-02 | cur02 |
| GVR-00067 | ACTIVE | HBB | c.93-21G&gt;A | p.? | NC\_000011.10:g.5226820C&gt;T | 11 | 5226820 | C | T | IVS-I-110 (G&gt;A) |   | BPLUS | 1 | 2025-01-28 | cur05 |
| GVR-00068 | ACTIVE | HBB | c.\*113A&gt;G | p.? | NC\_000011.10:g.5225485T&gt;C | 11 | 5225485 | T | C |   |   | BPLUS | 8 | 2021-03-21 | cur02 |
| GVR-00069 | ACTIVE | HBB | c.75T&gt;A | p.(Gly25=) | NC\_000011.10:g.5226947A&gt;T | 11 | 5226947 | A | T | Cd 24 (T&gt;A) |   | BPLUS | 14 | 2025-12-20 | cur02 |
| GVR-00070 | ACTIVE | HBB | c.20A&gt;C | p.(Glu7Ala) | NC\_000011.10:g.5227002T&gt;G | 11 | 5227002 | T | G |   | Hb G-Makassar | STRUCT | 22 | 2021-02-12 | cur02 |
| GVR-00071 | ACTIVE | HBB | c.\*111A&gt;G | p.? | NC\_000011.10:g.5225487T&gt;C | 11 | 5225487 | T | C |   |   | BPLUS | 2 | 2017-08-24 | cur11 |
| GVR-00074 | ACTIVE | HBB | c.364G&gt;T | p.(Glu122Ter) | NC\_000011.10:g.5225678C&gt;A | 11 | 5225678 | C | A | Cd 121 (G&gt;T) |   | B0 | 1 | 2023-09-28 | cur11 |
| GVR-00076 | ACTIVE | HBB | c.92+1G&gt;T | p.? | NC\_000011.10:g.5226929C&gt;A | 11 | 5226929 | C | A |   |   | B0 | 14 | 2017-02-02 | cur05 |
| GVR-00077 | ACTIVE | HBB | c.25\_26del | p.(Lys9ValfsTer14) | NC\_000011.10:g.5226996\_5226997del | 11 | 5226995 | CTT | C |   |   | B0 | 5 | 2017-11-26 | cur07 |
| GVR-00079 | ACTIVE | HBB | c.\[20A&gt;T;220G&gt;A\] | p.(Glu7Val); p.(Asp74Asn) | NC\_000011.10:g.5227002T&gt;A; NC\_000011.10:g.5226672C&gt;T | 11 |   |   |   |   | Hb C-Harlem; Hb C-Georgetown | STRUCT | 1 | 2019-09-22 | cur02 |
| GVR-00082 | ACTIVE | HBB | c.-80T&gt;A | p.? | NC\_000011.10:g.5227101A&gt;T | 11 | 5227101 | A | T |   |   | BPLUS | 14 | 2017-09-24 | cur02 |
| GVR-00083 | ACTIVE | HBB | c.184A&gt;T | p.(Lys62Ter) | NC\_000011.10:g.5226708T&gt;A | 11 | 5226708 | T | A | Cd 61 (A&gt;T) |   | B0 | 3 | 2019-12-16 | cur07 |
| GVR-00084 | ACTIVE | HBB | c.315+16G&gt;C | p.? | NC\_000011.10:g.5226561C&gt;G | 11 | 5226561 | C | G |   |   | BENIGN | 3 | 2022-08-08 | cur11 |
| GVR-00085 | ACTIVE | HBB | c.48G&gt;A | p.(Trp16Ter) | NC\_000011.10:g.5226974C&gt;T | 11 | 5226974 | C | T |   |   | B0 | 3 | 2023-10-13 | cur11 |
| GVR-00087 | ACTIVE | HBA2 | c.427T&gt;C | p.(Ter143GlnextTer31) |   | 16 |   |   |   |   | Hb Constant Spring | NON\_BETA | 5 | 2018-04-26 | cur07 |
| GVR-00088 | ACTIVE | HBB cluster |   |   | \~84 kb deletion, 5' breakpoint 3' of HBG1 | 11 |   |   |   |   | HPFH-2 (Ghanaian) | HPFH | 3 | 2022-11-14 | cur07 |
| GVR-00089 | ACTIVE | HBB | c.20del | p.(Glu7GlyfsTer13) | NC\_000011.10:g.5227002del | 11 | 5227001 | CT | C |   |   | B0 | 3 | 2020-05-12 | cur05 |
| GVR-00092 | ACTIVE | HBB | c.47G&gt;A | p.(Trp16Ter) | NC\_000011.10:g.5226975C&gt;T | 11 | 5226975 | C | T | Cd 15 (G&gt;A) |   | B0 | 5 | 2022-11-05 | cur11 |
| GVR-00095 | ACTIVE | HBB | c.27dup | p.(Ser10ValfsTer14) | NC\_000011.10:g.5226995dup | 11 | 5226994 | A | AC | Cd 8/9 (+G) |   | B0 | 3 | 2021-05-16 | cur02 |
| GVR-00096 | ACTIVE | HBB | c.126\_129del | p.(Phe42LeufsTer19) | NC\_000011.10:g.5226765\_5226768del | 11 | 5226762 | CAAAG | C | Cd 41/42 (-TTCT) |   | B0 | 1 | 2024-10-22 | cur07 |

… (21 more rows and more columns in the original file)

## HBB\_reference\_slice.gb

[Open the file](inputs/HBB_reference_slice.gb) · GB file, 4 KB

```
LOCUS       HBB_LOCUS_SLICE         1828 bp    DNA     linear   PRI 04-MAR-2026
DEFINITION  Homo sapiens hemoglobin subunit beta (HBB), gene with flanking
            sequence, coding-strand orientation.
ACCESSION   HBB_LOCUS_SLICE
SOURCE      Homo sapiens (human)
  ORGANISM  Homo sapiens
COMMENT     Registry working reference, HBB only. Sequence is written 5'->3'
            in the direction of HBB transcription.
            GRCh38: NC_000011.10, complement(5225404..5227231).
            GRCh37: NC_000011.9, complement(5246634..5248461).
            Transcript: NM_000518.5. Protein: NP_000509.1. Exon boundaries as
            annotated below.
FEATURES             Location/Qualifiers
     source          1..1828
                     /organism="Homo sapiens"
                     /mol_type="genomic DNA"
                     /chromosome="11"
                     /map="11p15.4"
     gene            161..1768
                     /gene="HBB"
     mRNA            join(161..302,433..655,1506..1768)
                     /gene="HBB"
                     /transcript_id="NM_000518.5"
     CDS             join(211..302,433..655,1506..1634)
                     /gene="HBB"
                     /codon_start=1
                     /product="hemoglobin subunit beta"
                     /protein_id="NP_000509.1"
                     /translation="MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFE
                     SFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPE
                     NFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH"
     exon            161..302
                     /gene="HBB"
                     /number=1
     exon            433..655
                     /gene="HBB"
                     /number=2
     exon            1506..1768
                     /gene="HBB"
                     /number=3
ORIGIN
        1 cctaagccag tgccagaaga gccaaggaca ggtacggctg tcatcactta gacctcaccc
       61 tgtggagcca caccctaggg ttggccaatc tactcccagg agcagggagg gcaggagcca
      121 gggctgggca taaaagtcag ggcagagcca tctattgctt acatttgctt ctgacacaac
      181 tgtgttcact agcaacctca aacagacacc atggtgcatc tgactcctga ggagaagtct
      241 gccgttactg ccctgtgggg caaggtgaac gtggatgaag ttggtggtga ggccctgggc
      301 aggttggtat caaggttaca agacaggttt aaggagacca atagaaactg ggcatgtgga
      361 gacagagaag actcttgggt ttctgatagg cactgactct ctctgcctat tggtctattt
      421 tcccaccctt aggctgctgg tggtctaccc ttggacccag aggttctttg agtcctttgg
      481 ggatctgtcc actcctgatg ctgttatggg caaccctaag gtgaaggctc atggcaagaa
      541 agtgctcggt gcctttagtg atggcctggc tcacctggac aacctcaagg gcacctttgc
      601 cacactgagt gagctgcact gtgacaagct gcacgtggat cctgagaact tcagggtgag
      661 tctatgggac gcttgatgtt ttctttcccc ttcttttcta tggttaagtt catgtcatag
      721 gaaggggata agtaacaggg tacagtttag aatgggaaac agacgaatga ttgcatcagt
      781 gtggaagtct caggatcgtt ttagtttctt ttatttgctg ttcataacaa ttgttttctt
      841 ttgtttaatt cttgctttct ttttttttct tctccgcaat ttttactatt atacttaatg
      901 ccttaacatt gtgtataaca aaaggaaata tctctgagat acattaagta acttaaaaaa
      961 aaactttaca cagtctgcct agtacattac tatttggaat atatgtgtgc ttatttgcat
     1021 attcataatc tccctacttt attttctttt atttttaatt gatacataat cattatacat
     1081 atttatgggt taaagtgtaa tgttttaata tgtgtacaca tattgaccaa atcagggtaa
     1141 ttttgcattt gtaattttaa aaaatgcttt cttcttttaa tatacttttt tgtttatctt
     1201 atttctaata ctttccctaa tctctttctt tcagggcaat aatgatacaa tgtatcatgc
     1261 ctctttgcac cattctaaag aataacagtg ataatttctg ggttaaggca atagcaatat
     1321 ctctgcatat aaatatttct gcatataaat tgtaactgat gtaagaggtt tcatattgct
     1381 aatagcagct acaatccagc taccattctg cttttatttt atggttggga taaggctgga
     1441 ttattctgag tccaagctag gcccttttgc taatcatgtt catacctctt atcttcctcc
     1501 cacagctcct gggcaacgtg ctggtctgtg tgctggccca tcactttggc aaagaattca
     1561 ccccaccagt gcaggctgcc tatcagaaag tggtggctgg tgtggctaat gccctggccc
     1621 acaagtatca ctaagctcgc tttcttgctg tccaatttct attaaaggtt cctttgttcc
     1681 ctaagtccaa ctactaaact gggggatatt atgaagggcc ttgagcatct ggattctgcc
     1741 taataaaaaa catttatttt cattgcaatg atgtatttaa attatttctg aatattttac
     1801 taaaaaggga atgtgggagg tcagtgca
//
```

## Hb\_fractions\_screening.csv

[Open the file](inputs/Hb_fractions_screening.csv) · CSV table, 6 KB

| subject\_id | cohort | age\_y | sex | sample\_date | hb\_g\_dl | mcv\_fl | hba\_pct | hba2\_pct | hbf\_pct | hbs\_pct | other\_hb\_pct | other\_hb\_zone | last\_transfusion | transfusions\_12mo | hydroxyurea |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-005 | S | 32 | M | 2026-06-14 | 9.8 | 102.0 | 0 | 2.1 | 22.4 | 74.1 |   |   |   | 0 | Y |
| 101-004 | S | 22 | F | 2026-08-15 | 10.8 | 68.1 | 16.1 | 4.7 | 6.6 | 72.6 |   |   |   | 0 | N |
| 101-008 | S | 13 | F | 2026-07-01 | 10.5 | 69.2 | 15.1 | 4.9 | 3.0 | 77.0 |   |   | 2025-08-25 | 0 | N |
| 101-009 | S | 12 | F | 2026-09-01 | 9.8 | 70.2 | 17.8 | 5.3 | 4.8 | 72.1 |   |   |   | 0 | N |
| 101-011 | S | 15 | F | 2026-06-28 | 8.6 | 66.4 | 0 | 5.0 | 7.1 | 87.9 |   |   |   | 0 | N |
| 101-012 | S | 32 | M | 2026-07-20 | 9.6 | 78.8 | 0 | 2.8 | 2.7 | 50.2 | 44.3 | D | 2025-10-21 | 0 | N |
| 101-003 | S | 29 | M | 2026-07-16 | 10.2 | 80.5 | 0 | 2.8 | 1.3 | 52.1 | 43.8 | C | 2025-12-01 | 0 | N |
| 101-013 | S | 18 | F | 2026-06-18 | 12.8 | 83.6 | 62.7 | 3.0 | 0.8 | 33.5 |   |   |   | 0 | N |
| 101-006 | S | 12 | M | 2026-08-17 | 8.5 | 66.5 | 0 | 5.4 | 11.4 | 83.2 |   |   |   | 0 | N |
| 101-001 | S | 18 | F | 2026-06-26 | 8.1 | 91.1 | 0 | 2.8 | 6.8 | 90.4 |   |   |   | 0 | N |
| 101-007 | S | 26 | F | 2026-07-01 | 12.9 | 81.5 | 0 | 1.7 | 27.4 | 70.9 |   |   |   | 0 | N |
| 101-010 | S | 13 | M | 2026-08-30 | 12.4 | 83.2 | 0 | 1.8 | 28.6 | 69.6 |   |   | 2025-05-29 | 0 | N |
| 101-002 | S | 21 | F | 2026-08-23 | 9.1 | 104.3 | 0 | 3.4 | 20.2 | 76.4 |   |   |   | 0 | Y |
| 104-010 | S | 29 | F | 2026-08-28 | 11.1 | 79.6 | 0 | 2.7 | 2.9 | 51.3 | 43.1 | unassigned | 2025-05-05 | 0 | N |
| 104-001 | S | 30 | M | 2026-09-03 | 9.6 | 85.5 | 65.8 | 3.1 | 2.2 | 28.9 |   |   | 2026-08-24 | 7 | N |
| 104-005 | S | 19 | M | 2026-08-21 | 8.4 | 63.7 | 0.0 | 5.8 | 10.2 | 84.0 |   |   |   | 0 | N |
| 104-007 | S | 18 | M | 2026-07-18 | 9.4 | 85.2 | 64.9 | 3.3 | 1.2 | 30.6 |   |   | 2026-07-05 | 7 | N |
| 104-004 | S | 25 | F | 2026-09-05 | 13.4 | 86.1 | 58.6 | 2.8 | 0.6 | 0 | 38.0 | unassigned |   | 0 | N |
| 104-008 | S | 12 | F | 2026-06-13 | 10.2 | 67.4 | 17.9 | 5.5 | 6.7 | 69.9 |   |   |   | 0 | N |
| 104-003 | S | 30 | F | 2026-07-28 | 9.6 | 84.6 | 62.8 | 2.7 | 1.1 |   | 33.4 | S+unassigned | 2026-07-13 | 7 | N |
| 104-009 | S | 22 | M | 2026-08-01 | 8.2 | 68.1 | 0 | 5.6 | 12.5 | 81.9 |   |   |   | 0 | N |
| 104-002 | S | 16 | M | 2026-09-02 | 11.5 | 76.1 | 0 | 3.2 | 1.5 | 55.4 | 39.9 | unassigned | 2025-01-31 | 0 | N |
| 104-006 | S | 16 | F | 2026-07-31 | 7.3 | 71.4 | 0 | 3.0 | 6.2 | 90.8 |   |   | 2025-05-28 | 0 | N |
| 107-006 | T | 35 | F | 2026-06-29 | 8.6 | 74.6 | 93.3 | 3.4 | 3.3 | 0 |   |   | 2026-06-03 | 12 | N |
| 107-007 | T | 15 | F | 2026-08-07 | 9.4 | 81.4 | 90.5 | 3.7 | 5.8 | 0 |   |   | 2026-07-15 | 14 | N |
| 107-003 | T | 23 | M | 2026-08-18 | 9.1 | 76.5 | 94.8 | 2.8 | 2.4 | 0 |   |   | 2026-07-24 | 17 | N |
| 107-009 | T | 22 | F | 2026-08-01 | 9.3 | 77.6 | 92.4 | 2.9 | 4.7 | 0 |   |   | 2026-07-07 | 14 | N |
| 107-010 | T | 19 | F | 2026-08-31 | 9.4 | 79.4 | 91.0 | 3.4 | 5.6 | 0 |   |   | 2026-08-16 | 11 | N |
| 107-008 | T | 26 | M | 2026-07-22 | 8.8 | 74.8 | 92.7 | 3.6 | 3.7 | 0 |   |   | 2026-06-29 | 12 | N |
| 107-004 | T | 26 | M | 2026-08-28 | 8.8 | 78.9 | 84.4 | 3.2 | 2.6 | 0 | 9.8 | E | 2026-08-03 | 12 | N |
| 107-001 | T | 16 | F | 2026-07-18 | 8.7 | 78.7 | 93.1 | 2.8 | 4.1 | 0 |   |   | 2026-06-21 | 13 | N |
| 107-005 | T | 20 | M | 2026-07-06 | 9.7 | 75.0 | 92.0 | 2.8 | 5.2 | 0 |   |   | 2026-06-09 | 13 | N |
| 107-002 | T | 30 | F | 2026-07-20 | 9.6 | 75.1 | 92.7 | 3.2 | 4.1 | 0 |   |   | 2026-07-03 | 13 | N |
| 110-006 | S | 35 | M | 2026-08-27 | 8.0 | 86.4 | 0 | 2.8 | 6.4 | 90.8 |   |   |   | 0 | N |
| 110-002 | S | 17 | M | 2026-07-11 | 8.8 | 85.4 | 0 | 2.9 | 6.4 | 62.9 | 27.8 | unassigned |   | 0 | N |
| 110-005 | S | 19 | M | 2026-07-09 | 10.9 | 72.0 | 19.0 | 5.3 | 5.1 | 70.6 |   |   | 2025-06-20 | 0 | N |
| 110-003 | S | 18 | M | 2026-06-15 | 7.7 | 67.6 | 0 | 5.3 | 9.9 | 84.8 |   |   | 2025-11-12 | 0 | N |
| 110-004 | S | 19 | F | 2026-07-13 | 10.9 | 77.6 | 0 | 3.0 | 2.6 | 52.0 | 42.4 | unassigned | 2025-03-27 | 0 | N |
| 110-007 | S | 14 | F | 2026-07-24 | 10.6 | 71.9 | 19.7 | 5.2 | 6.2 | 68.9 |   |   | 2025-11-05 | 0 | N |
| 110-001 | S | 23 | M | 2026-08-28 | 10.8 | 81.5 | 0 | 2.6 | 2.7 | 54.7 | 40.0 | unassigned |   | 0 | N |
| 112-003 | S | 22 | F | 2026-06-19 | 8.8 | 68.0 | 0 | 1.9 | 12.6 | 75.7 | 9.8 | unassigned | 2025-03-25 | 0 | N |
| 112-002 | S | 24 | M | 2026-08-09 | 7.8 | 84.6 | 0 | 2.9 | 6.1 | 91.0 |   |   |   | 0 | N |
| 112-004 | S | 14 | M | 2026-08-03 | 9.3 | 68.9 | 17.9 | 4.9 | 7.5 | 69.7 |   |   |   | 0 | N |
| 112-001 | S | 17 | M | 2026-06-16 | 9.8 | 80.4 | 0 | 3.2 | 2.8 | 51.0 | 43.0 | D | 2025-11-26 | 0 | N |
| 201-002 | T | 27 | M | 2026-06-15 | 10.2 | 77.4 | 92.2 | 2.9 | 4.9 | 0 |   |   | 2026-06-01 | 16 | N |
| 201-010 | T | 22 | M | 2026-06-25 | 8.9 | 80.4 | 91.7 | 3.4 | 4.9 | 0 |   |   | 2026-06-04 | 16 | N |
| 201-008 | T | 29 | M | 2026-08-02 | 9.1 | 75.9 | 91.4 | 3.1 | 5.5 | 0 |   |   | 2026-07-15 | 12 | N |
| 201-005 | T | 26 | F | 2026-06-14 | 9.0 | 80.7 | 93.6 | 3.1 | 3.3 | 0 |   |   | 2026-05-27 | 12 | N |
| 201-007 | T | 27 | M | 2026-07-14 | 10.2 | 80.0 | 93.4 | 2.7 | 3.9 | 0 |   |   | 2026-06-25 | 16 | N |
| 201-004 | T | 12 | M | 2026-07-17 | 9.8 | 76.0 | 92.6 | 3.6 | 3.8 | 0 |   |   | 2026-06-22 | 17 | N |
| 201-001 | T | 27 | F | 2026-09-03 | 10.1 | 80.4 | 91.0 | 3.2 | 5.8 | 0 |   |   | 2026-08-07 | 17 | N |
| 201-003 | T | 15 | M | 2026-06-10 | 8.8 | 75.9 | 91.6 | 2.7 | 5.7 | 0 |   |   | 2026-05-25 | 18 | N |
| 201-009 | T | 28 | F | 2026-06-13 | 8.5 | 77.2 | 93.6 | 3.0 | 3.4 | 0 |   |   | 2026-05-17 | 13 | N |
| 201-006 | T | 25 | F | 2026-07-04 | 8.6 | 77.2 | 91.8 | 3.2 | 5.0 | 0 |   |   | 2026-06-10 | 12 | N |
| 203-001 | T | 35 | M | 2026-07-03 | 9.2 | 76.3 | 94.6 | 2.6 | 2.8 | 0 |   |   | 2026-06-16 | 17 | N |
| 203-004 | T | 34 | M | 2026-06-18 | 8.8 | 81.7 | 92.7 | 3.1 | 4.2 | 0 |   |   | 2026-05-26 | 15 | N |
| 203-005 | T | 16 | M | 2026-06-23 | 8.5 | 76.5 | 92.4 | 3.3 | 4.3 | 0 |   |   | 2026-06-08 | 15 | N |
| 203-002 | T | 19 | M | 2026-06-13 | 9.1 | 78.5 | 94.1 | 3.6 | 2.3 | 0 |   |   | 2026-05-21 | 17 | N |
| 203-003 | T | 23 | M | 2026-08-17 | 9.4 | 79.2 | 92.7 | 3.1 | 4.2 | 0 |   |   | 2026-07-22 | 14 | N |

… (25 more rows and more columns in the original file)

## LKM-204\_family\_studies\_log.docx

[Open the file](inputs/LKM-204_family_studies_log.docx) · Word document, 37 KB

Running log kept by the trial office · Last updated 16 September 2026 · Andre Rojas

| **Subject** | **Received** | **Study**                                | **Result**                                                                                                                      |
|-------------|--------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| 107-002     | 04 Aug       | Parents, HBB sequencing                  | Both heterozygous for c.118C\>T.                                                                                                |
| 305-009     | 24 Aug       | Parents, RDB + sequencing                | Mother Cd 41/42 (-TTCT). Father Cd 27/28 (+C).                                                                                  |
| 101-007     | 29 Jul       | Parents, Hb fractions; subject, gap-PCR  | Father: Hb A 59%, Hb S 37%. Mother: no Hb S; Hb F 24.6%, A2 2.0%, MCV 80. Subject: HPFH-2 (Ghanaian) junction fragment present. |
| 201-002     | 02 Jul       | Parents, ARMS                            | Mother IVS-I-110. Father IVS-I-6.                                                                                               |
| 104-005     | 08 Sep       | Parents, Hb fractions                    | Father: Hb A 61%, Hb S 35%. Mother: no Hb S; MCV 63, A2 5.7%, Hb F 0.9%. Mother not sequenced.                                  |
| 305-004     | 20 Jul       | Parents, Hb fractions                    | Father: Hb E 27%, remainder A. Mother: no Hb E; MCV 64, A2 5.8%, Hb F 1.1%. Mother not sequenced.                               |
| 104-010     | 10 Sep       | Mother, Hb fractions                     | Hb A 60%, Hb S 36%. Father not available.                                                                                       |
| 203-005     | 09 Jul       | Parents                                  | First cousins. Both heterozygous for Cd 6 (-A).                                                                                 |
| 201-005     | 30 Jun       | Parents, ARMS for Cd 39 and Hb fractions | Father Cd 39 heterozygous. Mother Cd 39 negative; MCV 64, A2 5.6%, Hb F 1.3%. Parentage confirmed by STR.                       |
| 104-003     | 12 Aug       | Family                                   | Parents not available. No pre-transfusion fractions on file at site.                                                            |
| 101-010     | 09 Sep       | Family                                   | Parents not available. Site confirms never on hydroxyurea.                                                                      |
| 104-007     | 03 Sep       | Pre-transfusion fractions                | Requested from outside hospital. Reply 11 Sep: never measured. Adopted, no family samples.                                      |
| 107-007     | 26 Aug       | Family; alpha genes                      | Parents overseas, no samples. Alpha-globin genotype not done.                                                                   |
| 402-003     | 10 Sep       | Parents, sequencing                      | Mother c.92+5G\>C. Father c.27dup.                                                                                              |

Central laboratory repeat runs (Donald Hamilton, Norcross): DNA for all 84 subjects is banked. Assays available on a repeat run are β-globin cluster MLPA, including the upstream control region; α-globin cluster MLPA; long-range phasing of HBB; and HBB sequencing with alternative primers. A slot is one subject and may carry more than one assay.

Trace files for sites 201, 203, 305 and 402 stay with the site laboratories and can be requested through the trial office. No traces are held in Atlanta.

## LKM-204\_protocol\_extract\_5.2\_9.4.pdf

[Open the file](inputs/LKM-204_protocol_extract_5.2_9.4.pdf) · PDF, 45 KB

```
LKM-204 Amendment 2 · Confidential
Page 1
LKM-204 Clinical Study Protocol, Amendment 2
Larkmoor Therapeutics, Inc. · Extract for vendors: sections 5.2 and 9.4 · Approved 11 May 2026
5.2 Genotype eligibility
5.2.1 Cohort T enrols participants with transfusion-dependent β-thalassaemia (TDT), defined as at
least eight red-cell transfusions in the 12 months before screening. Cohort S enrols participants with
sickle cell disease (SCD) and at least two vaso-occlusive events per year over the previous two years.
5.2.2 Clinical eligibility under 5.2.1 is assessed separately by the investigator. It does not replace the
genotype requirements in 9.4, and a participant who meets one may fail the other.
9.4 Genotype strata
9.4.1 Each participant is assigned to one stratum from the two β-globin alleles on record in the
registry. Randomisation is blocked within stratum.
Stratum
Cohort
Genotype
T1
T
Both alleles are β0, as defined in 9.4.2.
T2
T
Two disease alleles, at least one of which is not β0. HbE/β-thalassaemia of any
severity belongs here.
S1
S
βS/βS or βS/β0.
S2
S
βS/β+, including βS with a Lepore allele.
GI
T or S
Genotype-ineligible. (a) One β-globin allele is normal. (b) Either allele is a
hereditary persistence of fetal haemoglobin (HPFH) deletion. (c) HbE/HbE. (d) βS
with any allele of registry class STRUCT or STRUCT_BPLUS other than a second βS;
a complex allele that carries βS together with another change is treated as that
complex allele, not as βS.
9.4.2 For stratification, a β0 allele is one of registry class B0 or DB0. IVS-I-110 (G→A) is grouped with
the β0 alleles because of its low residual output, whatever class the registry gives it. All other BPLUS,
STRUCT_BPLUS and DBPLUS alleles are non-β0.
9.4.3 Where an allele is incompletely characterised, or the phase of two changes is not established,
the participant may be assigned provisionally if every genotype still compatible with the laboratory
and family evidence falls in the same stratum. If the compatible genotypes fall in more than one
stratum, GI included, the participant is placed on HOLD and is not released to randomisation.
9.4.4 Stratum is locked on release to the randomisation system. A participant released in the wrong
stratum cannot be moved and is counted as a major protocol deviation.
9.4.5 Participants on HOLD at the 2 October 2026 cut-off are carried to the next enrolment window.
No stratum may be assigned on the basis of likelihood alone.
9.4.6 Counts by stratum, including GI and HOLD, are reported to the Data Safety Monitoring Board
before each enrolment window opens.
```

## Site402\_Birmingham\_HBB\_sequencing.csv

[Open the file](inputs/Site402_Birmingham_HBB_sequencing.csv) · CSV table, 2 KB

| subject\_id | lab\_ref | reported | transcript | variant\_1 | variant\_1\_traditional | variant\_2 | variant\_2\_traditional | zygosity\_text | method | authorised\_by |
|---|---|---|---|---|---|---|---|---|---|---|
| 402-001 | WMH26-13555 | 17/06/2026 | NM\_000518.4 | c.92+5G&gt;C | IVS-I-5 (G&gt;C) | c.92+5G&gt;C | IVS-I-5 (G&gt;C) | homozygous | Sanger, full gene | BMS 114 |
| 402-002 | WMH26-16478 | 22/07/2026 | NM\_000518.4 | c.27\_28insG | CD8/9 (+G) | 619bp deletion (gap-PCR) |   | compound heterozygous | Sanger, full gene + gap-PCR | BMS 114 |
| 402-003 | WMH26-16117 | 31/08/2026 | NM\_000518.4 | c.27\_28insG | CD8/9 (+G) | c.92+5G&gt;C | IVS-I-5 (G&gt;C) | compound heterozygous | Sanger, full gene | BMS 114 |
| 402-004 | WMH26-12587 | 15/08/2026 | NM\_000518.4 | c.124\_127delTTCT | CD41/42 (-TTCT) | c.92+1G&gt;T | IVS-I-1 (G&gt;T) | compound heterozygous | Sanger, full gene | BMS 114 |
| 402-005 | WMH26-15637 | 20/06/2026 | NM\_000518.4 | c.51delC |   | c.92+5G&gt;C | IVS-I-5 (G&gt;C) | compound heterozygous | Sanger, full gene | BMS 114 |
| 402-006 | WMH26-15736 | 24/06/2026 | NM\_000518.4 | c.111delT |   | c.47G&gt;A | CD15 (G&gt;A) | compound heterozygous | Sanger, full gene | BMS 127 |
| 402-007 | WMH26-16022 | 09/07/2026 | NM\_000518.4 | c.20A&gt;T | HbS | c.92+2T&gt;C |   | compound heterozygous | Sanger, full gene | BMS 127 |
| 402-008 | WMH26-15373 | 29/08/2026 | NM\_000518.4 | c.35delT |   | c.92+1G&gt;A | IVS-I-1 (G&gt;A) | compound heterozygous | Sanger, full gene | BMS 127 |
| 402-009 | WMH26-17942 | 03/07/2026 | NM\_000518.4 | c.118C&gt;T | CD39 (C&gt;T) | c.93-21G&gt;A | IVS-I-5 (G&gt;C) | compound heterozygous | Sanger, full gene | BMS 114 |
| 402-010 | WMH26-14397 | 24/06/2026 | NM\_000518.4 | c.20A&gt;T | HbS | c.316-3C&gt;A |   | compound heterozygous | Sanger, full gene | BMS 127 |
| 402-011 | WMH26-16823 | 17/07/2026 | NM\_000518.4 | c.377\_393del17 |   | c.92+5G&gt;C | IVS-I-5 (G&gt;C) | compound heterozygous | Sanger, full gene | BMS 127 |

## Site\_reports\_110\_112\_203.pdf

[Open the file](inputs/Site_reports_110_112_203.pdf) · PDF, 107 KB

```
--- page 1 of 17 ---
LKM-204 site laboratory reports
Page 1
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-001    Accession: HL26-04235    Age/Sex: 23 M
Collected: August 28, 2026    Reported: September 11, 2026
HEMOGLOBIN STUDIES
Hb 10.8 g/dL; MCV 81.5 fL. Capillary electrophoresis: Hb A2 2.6%, Hb F 2.7%, Hb S 54.7%, Variant
40.0%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, heterozygous
β7(A4) GAG→AAG, Glu→Lys, heterozygous
INTERPRETATION
Compound heterozygote: Hb S and a second β-chain variant, β Glu7Lys. Two abnormal bands, no
Hb A.
Electronically signed: Michael Evans, MD

--- page 2 of 17 ---
LKM-204 site laboratory reports
Page 2
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-002    Accession: HL26-04533    Age/Sex: 17 M
Collected: July 11, 2026    Reported: July 16, 2026
HEMOGLOBIN STUDIES
Hb 8.8 g/dL; MCV 85.4 fL. Capillary electrophoresis: Hb A2 2.9%, Hb F 6.4%, Hb S 62.9%, Variant
27.8%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, homozygous
INTERPRETATION
Sickle cell anemia. The additional band is Hb G-Philadelphia with its S/G hybrid; confirmed by
globin chain separation. β-globin gene sequenced in full, no other change.
Electronically signed: Michael Evans, MD

--- page 3 of 17 ---
LKM-204 site laboratory reports
Page 3
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-003    Accession: HL26-04591    Age/Sex: 18 M
Collected: June 15, 2026    Reported: June 26, 2026
HEMOGLOBIN STUDIES
Hb 7.7 g/dL; MCV 67.6 fL. Capillary electrophoresis: Hb A2 5.3%, Hb F 9.9%, Hb S 84.8%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, heterozygous
β39(C5) CAG→TAG, Gln→stop, heterozygous
INTERPRETATION
Hb S / beta-zero thalassemia.
Electronically signed: Michael Evans, MD

--- page 4 of 17 ---
LKM-204 site laboratory reports
Page 4
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-004    Accession: HL26-03446    Age/Sex: 19 F
Collected: July 13, 2026    Reported: July 25, 2026
HEMOGLOBIN STUDIES
Hb 10.9 g/dL; MCV 77.6 fL. Capillary electrophoresis: Hb A2 3.0%, Hb F 2.6%, Hb S 52.0%, Variant
42.4%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, heterozygous
β22(B4) GAA→AAA, Glu→Lys, heterozygous
INTERPRETATION
Hb S / Hb E-Saskatoon. Two abnormal bands, no Hb A.
Electronically signed: Michael Evans, MD

--- page 5 of 17 ---
LKM-204 site laboratory reports
Page 5
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-005    Accession: HL26-04584    Age/Sex: 19 M
Collected: July 9, 2026    Reported: July 20, 2026
HEMOGLOBIN STUDIES
Hb 10.9 g/dL; MCV 72.0 fL. Capillary electrophoresis: Hb A 19.0%, Hb A2 5.3%, Hb F 5.1%, Hb S
70.6%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, heterozygous
Promoter −88 C→T, heterozygous
INTERPRETATION
Hb S / beta-plus thalassemia.
Electronically signed: Michael Evans, MD

--- page 6 of 17 ---
LKM-204 site laboratory reports
Page 6
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-006    Accession: HL26-03421    Age/Sex: 35 M
Collected: August 27, 2026    Reported: September 3, 2026
HEMOGLOBIN STUDIES
Hb 8.0 g/dL; MCV 86.4 fL. Capillary electrophoresis: Hb A2 2.8%, Hb F 6.4%, Hb S 90.8%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, homozygous
INTERPRETATION
Sickle cell anemia.
Electronically signed: Michael Evans, MD

--- page 7 of 17 ---
LKM-204 site laboratory reports
Page 7
Savannah River Regional Medical Center
Hemoglobin Laboratory · Augusta, Georgia
Study subject: 110-007    Accession: HL26-03587    Age/Sex: 14 F
Collected: July 24, 2026    Reported: July 29, 2026
HEMOGLOBIN STUDIES
Hb 10.6 g/dL; MCV 71.9 fL. Capillary electrophoresis: Hb A 19.7%, Hb A2 5.2%, Hb F 6.2%, Hb S
68.9%.
BETA-GLOBIN GENE (Sanger, exons 1-3 and introns, promoter to poly A)
β6(A3) GAG→GTG, Glu→Val, heterozygous
Promoter −29 A→G, heterozygous
INTERPRETATION
Hb S / beta-plus thalassemia. Father carries −29 A→G.
Electronically signed: Michael Evans, MD

--- page 8 of 17 ---
LKM-204 site laboratory reports
Page 8
PEARL VALLEY UNIVERSITY HOSPITAL
Clinical Molecular Diagnostics · Jackson, Mississippi
Subject ID
112-001
Order no.
M478794
Age / sex
17 / M
Collected
06/16/2026
Test
HBB full gene analysis
Resulted
06/22/2026
Allele
Result
Allele 1
HbS
Allele 2
HbD-Los Angeles [β121(GH4) Glu→Gln]
Fraction
Hb A2
Hb F
Hb S
Variant
%
3.2
2.8
51.0
43.0
Comment. S/D disease
Nomenclature: amino acid positions are given without the initiator methionine.
Reviewed by Luis Cruz, PhD

--- page 9 of 17 ---
LKM-204 site laboratory reports
Page 9
PEARL VALLEY UNIVERSITY HOSPITAL
Clinical Molecular Diagnostics · Jackson, Mississippi
Subject ID
112-002
Order no.
M459182
Age / sex
24 / M
Collected
08/09/2026
Test
HBB full gene analysis
Resulted
08/17/2026
Allele
Result
Allele 1
HbS, p.E6V
Allele 2
HbS, p.E6V
Fraction
Hb A2
Hb F
Hb S
%
2.9
6.1
91.0
Comment. SS disease, both alleles
Nomenclature: amino acid positions are given without the initiator methionine.
Reviewed by Luis Cruz, PhD

--- page 10 of 17 ---
LKM-204 site laboratory reports
Page 10
PEARL VALLEY UNIVERSITY HOSPITAL
Clinical Molecular Diagnostics · Jackson, Mississippi
Subject ID
112-003
Order no.
M457580
Age / sex
22 / F
Collected
06/19/2026
Test
HBB full gene analysis
Resulted
06/27/2026
Allele
Result
Allele 1
HbS
Allele 2
Hb Lepore-Boston-Washington (gap-PCR positive)
Fraction
Hb A2
Hb F
Hb S
Variant
%
1.9
12.6
75.7
9.8
Comment. S/Lepore. Lepore band in A2 region.
Nomenclature: amino acid positions are given without the initiator methionine.
Reviewed by Luis Cruz, PhD

--- page 11 of 17 ---
LKM-204 site laboratory reports
Page 11
PEARL VALLEY UNIVERSITY HOSPITAL
Clinical Molecular Diagnostics · Jackson, Mississippi
Subject ID
112-004
Order no.
M440445
Age / sex
14 / M
Collected
08/03/2026
Test
HBB full gene analysis
Resulted
08/14/2026
Allele
Result
Allele 1
HbS
Allele 2
Poly A signal AATAAA→AACAAA
Fraction
Hb A
Hb A2
Hb F
Hb S
%
17.9
4.9
7.5
69.7
Comment. S/β+ thalassemia. Mother carries the poly A change.
Nomenclature: amino acid positions are given without the initiator methionine.
Reviewed by Luis Cruz, PhD

--- page 12 of 17 ---
LKM-204 site laboratory reports
Page 12
Ospedale Santa Rosalia Nuovo
U.O. Talassemia e Emoglobinopatie – Laboratorio di Genetica, Palermo
REFERTO N. 814/2026
Soggetto: 203-001   Sesso: M   Età: 35
Prelievo: 03/07/2026   Referto: 17/07/2026
Ultima trasfusione: 16/06/2026
Analisi molecolare del gene β-globinico
Allele 1: β° 39 (C→T)
Allele 2: IVS-I nt 110 (G→A)
Conclusione: Eterozigosi composta
Il responsabile: Dott.ssa Heather Wilson

--- page 13 of 17 ---
LKM-204 site laboratory reports
Page 13
Ospedale Santa Rosalia Nuovo
U.O. Talassemia e Emoglobinopatie – Laboratorio di Genetica, Palermo
REFERTO N. 902/2026
Soggetto: 203-002   Sesso: M   Età: 19
Prelievo: 13/06/2026   Referto: 21/06/2026
Ultima trasfusione: 21/05/2026
Analisi molecolare del gene β-globinico
Allele 1: β° 39 (C→T)
Allele 2: IVS-I nt 6 (T→C)
Conclusione: Eterozigosi composta
Il responsabile: Dott.ssa Heather Wilson

--- page 14 of 17 ---
LKM-204 site laboratory reports
Page 14
Ospedale Santa Rosalia Nuovo
U.O. Talassemia e Emoglobinopatie – Laboratorio di Genetica, Palermo
REFERTO N. 785/2026
Soggetto: 203-003   Sesso: M   Età: 23
Prelievo: 17/08/2026   Referto: 24/08/2026
Ultima trasfusione: 22/07/2026
Analisi molecolare del gene β-globinico
Allele 1: delezione di 44 bp: ultimi 17 nt dell'esone 1 e primi 27 nt dell'IVS-I
Allele 2: β° 39 (C→T)
Conclusione: Eterozigosi composta. Delezione confermata mediante sequenziamento.
Il responsabile: Dott.ssa Heather Wilson

--- page 15 of 17 ---
LKM-204 site laboratory reports
Page 15
Ospedale Santa Rosalia Nuovo
U.O. Talassemia e Emoglobinopatie – Laboratorio di Genetica, Palermo
REFERTO N. 717/2026
Soggetto: 203-004   Sesso: M   Età: 34
Prelievo: 18/06/2026   Referto: 01/07/2026
Ultima trasfusione: 26/05/2026
Analisi molecolare del gene β-globinico
Allele 1: (δβ)° siciliana (gap-PCR)
Allele 2: β° 39 (C→T)
Conclusione: Eterozigosi composta
Il responsabile: Dott.ssa Heather Wilson

--- page 16 of 17 ---
LKM-204 site laboratory reports
Page 16
Ospedale Santa Rosalia Nuovo
U.O. Talassemia e Emoglobinopatie – Laboratorio di Genetica, Palermo
REFERTO N. 1208/2026
Soggetto: 203-005   Sesso: M   Età: 16
Prelievo: 23/06/2026   Referto: 06/07/2026
Ultima trasfusione: 08/06/2026
Analisi molecolare del gene β-globinico
Allele 1: β° 6 (−A)
Allele 2: β° 6 (−A)
Conclusione: Omozigosi
Il responsabile: Dott.ssa Heather Wilson

--- page 17 of 17 ---
LKM-204 site laboratory reports
Page 17
Ospedale Santa Rosalia Nuovo
U.O. Talassemia e Emoglobinopatie – Laboratorio di Genetica, Palermo
REFERTO N. 1130/2026
Soggetto: 203-006   Sesso: M   Età: 25
Prelievo: 16/07/2026   Referto: 22/07/2026
Ultima trasfusione: 23/06/2026
Analisi molecolare del gene β-globinico
Allele 1: IVS-I nt 6 (T→C)
Allele 2: IVS-I nt 6 (T→C)
Conclusione: Omozigosi. Entrambi i genitori portatori.
Il responsabile: Dott.ssa Heather Wilson
```

## Sites\_201\_305\_beta\_globin\_results.xlsx

[Open the file](inputs/Sites_201_305_beta_globin_results.xlsx) · Excel workbook, 7 KB

**Sheet: Site 305 Bangkok**

| Chao Phraya Thalassemia Centre, Bangkok - Molecular Laboratory |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Results for trial LKM-204 screening (beta-globin common mutation panel; direct sequencing where stated) |   |   |   |   |   |   |   |
| Subject | Lab no. | Reported | Allele A | Allele B | Method | Remarks | Signed |
| 305-001 | CP-26-3375 | 2026-06-23 | Cd 26 (GAG→AAG) | Cd 41/42 (-TTCT) | ARMS |   | Mei Turner |
| 305-002 | CP-26-3619 | 2026-07-02 | Cd 17 (AAG→TAG) | Cd 41/42 (-TCTT) | RDB |   | Mei Turner |
| 305-003 | CP-26-3728 | 2026-06-27 | Cd 41/42 (-TTCT) | Cd 41/42 (-CTTT) | ARMS | pat. chr. typed at Khon Kaen, mat. chr. typed here | Mei Turner |
| 305-004 | CP-26-2159 | 2026-07-14 | Cd 26 (GAG→AAG) | Cd 26 (GAG→AAG) | RDB | RDB: mutant probe only, no normal signal | Mei Turner |
| 305-005 | CP-26-3689 | 2026-08-07 | Cd 26 (GAG→AAG) | Cd 71/72 (+A) | ARMS |   | Mei Turner |
| 305-006 | CP-26-3429 | 2026-09-03 | IVS-II-654 (C→T) | Cd 17 (AAG→TAG) | RDB |   | Mei Turner |
| 305-007 | CP-26-3945 | 2026-07-05 | Cd 26 (GAG→AAG) | Constant Spring (TAA→CAA) | RDB | RDB β panel: 1 mutant signal. Term. codon PCR pos. | Mei Turner |
| 305-008 | CP-26-2331 | 2026-07-28 | nt -28 (A→G) | Cd 41/42 (-TTCT) | RDB |   | Mei Turner |
| 305-009 | CP-26-3060 | 2026-08-17 | Cd 27/28 (+C) | Cd 41/42 (-TTCT) | Direct seq. | Cd 27/28 by direct seq. | Mei Turner |
| 305-010 | CP-26-2879 | 2026-08-11 | Cd 26 (GAG→AAG) | Cd 19 (AAC→AGC) | RDB | Hb Malay | Mei Turner |
| 305-011 | CP-26-2308 | 2026-07-14 | Init. codon (ATG→ACG) | Cd 17 (AAG→TAG) | Direct seq. | direct seq. | Mei Turner |
| 305-012 | CP-26-2610 | 2026-08-30 | IVS-I-1 (G→T) | IVS-I-5 (G→C) | RDB |   | Mei Turner |
| 305-013 | CP-26-3597 | 2026-07-11 | nt -31 (A→G) | Cd 41/42 (-TTCT) | ARMS | grandmother Japanese | Mei Turner |

**Sheet: Site 201 Thessaloniki**

| Aristea General Hospital, Thessaloniki - Haemoglobinopathy Unit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Results for trial LKM-204 screening (copied from ward book) |   |   |   |   |   |   |   |
| Subject | Lab no. | Reported | Allele A | Allele B | Method | Remarks | Signed |
| 201-001 | 827/26 | 2026-09-12 | IVS-I-110 (G→A) | IVS-I-110 (G→A) | DGGE |   | Adam Ramos |
| 201-002 | 596/26 | 2026-06-26 | IVS-I-110 (G→A) | IVS-I-6 (T→C) | ARMS |   | Adam Ramos |
| 201-003 | 573/26 | 2026-06-16 | Cd 39 (CAG→TAG) | IVS-I-1 (G→A) | DGGE | also Cd 2 (CAC→CAT) | Adam Ramos |
| 201-006 | 552/26 | 2026-07-18 | Cd 5 (-CT) | Cd 6 (-A) | ARMS |   | Adam Ramos |
| 201-007 | 865/26 | 2026-07-21 | IVS-II-1 (G→A) | IVS-I-110 (G→A) | DGGE |   | Adam Ramos |
| 201-004 | 545/26 | 2026-07-22 | IVS-I-110 (G→A) | IVS-II-745 (C→G) | ARMS |   | Adam Ramos |
| 201-005 | 415/26 | 2026-06-22 | Cd 39 (CAG→TAG) | Cd 39 (CAG→TAG) | Sanger | Sanger ex 1-2, single amplicon; primer-site change not excluded | Adam Ramos |
| 201-008 | 630/26 | 2026-08-09 | IVS-II-849 (A→G) | Cd 39 (CAG→TAG) | Sanger | also Cd 2 (CAC→CAT) | Adam Ramos |
| 201-009 | 580/26 | 2026-06-22 | nt -87 (C→G) | IVS-I-110 (G→A) | DGGE |   | Adam Ramos |
| 201-010 | 731/26 | 2026-07-03 | IVS-I-116 (T→G) | Cd 44 (-C) | ARMS |   | Adam Ramos |
