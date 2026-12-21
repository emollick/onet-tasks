# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SOP-RPT-014\_v7\_naming\_and\_results.docx

[Open the file](inputs/SOP-RPT-014_v7_naming_and_results.docx) · Word document, 39 KB

#### Naming variants and calling results, Recessive Panel 8

| **Owner**                | **Approved by**                      | **Effective** | **Replaces**            |
|--------------------------|--------------------------------------|---------------|-------------------------|
| Keith Simmons, Reporting | Harold Cox, DVM, Laboratory Director | 3 August 2026 | Version 6 (12 May 2025) |

##### 1. Scope

This procedure covers how variants found on Recessive Panel 8 are named on certificates, how a result is called for each dog at each locus, and when a released certificate has to be amended. It applies to joint batch files and to single-dog files.

##### 2. Source files

Contigs, transcripts and annotation come from panel release v6 (August 2026). The locus list and the variant catalogue are kept by the curator in one workbook. Only records with FILTER = PASS are named or counted.

##### 3. Names

**3.1** Names follow HGVS nomenclature. Coding (c.) and protein (p.) names are given against the current transcript in the locus list, not against the contig. Genomic (g. or m.) names are given against the contig. The accession and version go in front of every g., m. and c. name.

**3.2** Every allele a dog carries that differs from the transcript is named, with its zygosity: het, hom, or mt for BV-07.

**3.3** Where HGVS leaves a choice, the laboratory uses: three-letter amino acids; \* for a stop; protein names in parentheses because they are predicted; the long form for frameshifts, as in p.(Arg97Profs\*23); del or dup and not bracketed repeat counts; no bases written after del or dup.

**3.4** A variant that changes either of the two intronic bases next to an exon, or that runs across an exon edge, is given p.? because its effect on the protein cannot be predicted. All other variants outside the coding sequence are given p.(=).

##### 4. Effect

Use one of these terms: nonsense, frameshift, start lost, splice, missense, in-frame, synonymous, non-coding.

A variant is reportable when it is in the catalogue, whatever its effect, or when its effect is nonsense, frameshift, start lost or splice. "Splice" means any variant given p.? under 3.4, in any intron of the transcript. Other variants are named on the certificate but do not count towards the result.

##### 5. Results

| **Result**              | **Meaning**                                                                                  |
|-------------------------|----------------------------------------------------------------------------------------------|
| Clear                   | Neither copy of the gene carries a reportable variant.                                       |
| Carrier                 | One of the two copies carries a reportable variant.                                          |
| At risk                 | Both copies carry a reportable variant, the same one or two different ones.                  |
| Phase unresolved        | The result depends on which copy the variants sit on, and the batch file does not settle it. |
| No result               | A genotype that could change the result is missing.                                          |
| Detected / Not detected | BV-07 only. Used in place of the terms above.                                                |

##### 6. Amending a released certificate

**6.1** Amend when the result changes.

**6.2** Amend when a name on the certificate (c. or m., p., or zygosity) is not the name that section 3 gives, or when a variant is missing or should not be there.

**6.3** Do not amend only because bases are written after del or dup (c.35delG for c.35del). The meaning is the same.

**6.4** The amended certificate carries the old number with the suffix A1. The log shows the old and new entries and the reason.

##### 7. Export layouts

The laboratory system imports two CSV files per batch, UTF-8 with a header row. Columns are in this order.

| **File**               | **One row per**                | **Columns**                                                                           |
|------------------------|--------------------------------|---------------------------------------------------------------------------------------|
| names\_\<batch\>.csv   | dog and allele                 | batch, dog_id, locus, zygosity, g_name, c_name, p_name, effect, catalogue_no, comment |
| results\_\<batch\>.csv | dog and locus, including Clear | batch, dog_id, locus, result, comment                                                 |

For BV-07 the m. name goes in g_name and c_name is left empty. The comment column is free text.

## batch\_2610\_joint.vcf

[Open the file](inputs/batch_2610_joint.vcf) · VCF file, 36 KB

```
##fileformat=VCFv4.2
##fileDate=20260929
##reference=file:///ref/panel/BVG_panel_v6/panel_contigs.fa
##source=HaplotypeCaller (joint, 24 samples); indel re-caller (IR) for homopolymer and STR targets
##bcftools_concatCommand=concat -a -Ov hc.phased.vcf.gz ir.vcf.gz; Date=Tue Sep 29 18:42:10 2026
##contig=<ID=BVG_C01.2,length=4299>
##contig=<ID=BVG_C02.2,length=4924>
##contig=<ID=BVG_C03.3,length=3908>
##contig=<ID=BVG_C04.2,length=4115>
##contig=<ID=BVG_C05.2,length=4461>
##contig=<ID=BVG_C06.2,length=3598>
##contig=<ID=BVG_MT.1,length=16731>
##contig=<ID=BVG_C08.1,length=4081>
##FILTER=<ID=PASS,Description="All filters passed">
##FILTER=<ID=LowQual,Description="QD < 2.0 || FS > 60.0">
##INFO=<ID=AC,Number=A,Type=Integer,Description="Allele count in genotypes">
##INFO=<ID=AN,Number=1,Type=Integer,Description="Total number of alleles in called genotypes">
##INFO=<ID=CALLER,Number=1,Type=String,Description="Caller that produced the record: HC or IR">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
##FORMAT=<ID=AD,Number=R,Type=Integer,Description="Allelic depths">
##FORMAT=<ID=DP,Number=1,Type=Integer,Description="Read depth">
##FORMAT=<ID=GQ,Number=1,Type=Integer,Description="Genotype quality">
##FORMAT=<ID=PS,Number=1,Type=Integer,Description="Phase set identifier">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	D26-40112	D26-40113	D26-40119	D26-40126	D26-40131	D26-40138	D26-40140	D26-40147	D26-40152	D26-40155	D26-40163	D26-40170	D26-40171	D26-40184	D26-40188	D26-40195	D26-40201	D26-40206	D26-40213	D26-40219	D26-40220	D26-40234	D26-40241	D26-40247
BVG_C01.2	518	.	G	A	2759.48	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:246,0:247:99:.	0/0:261,0:261:99:.	0/1:138,135:273:99:.	0/0:299,0:299:99:.	0/0:224,0:224:99:.	0/0:288,0:288:99:.	0/0:85,0:86:99:.	0/0:178,0:178:99:.	0/0:155,0:155:99:.	0/0:204,0:204:99:.	0/0:61,0:61:99:.	0/0:161,0:162:99:.	0/0:103,0:104:99:.	0/0:98,0:98:99:.	0/0:92,0:93:99:.	0/0:90,0:90:99:.	0/0:58,0:58:99:.	0/0:111,0:111:99:.	0/0:303,0:303:99:.	0/0:281,0:281:99:.	0/0:131,0:132:99:.	0/0:304,0:304:99:.	0/0:196,0:196:99:.	0/0:104,0:104:99:.
BVG_C01.2	1759	.	A	G	4072.28	PASS	AC=6;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/1:148,138:286:99:.	0/0:62,0:63:99:.	0/0:164,0:164:99:.	0/0:297,0:297:99:.	0/0:125,0:125:99:.	0/1:75,67:142:99:.	0/0:212,0:212:99:.	0/0:209,0:210:99:.	0/0:73,0:74:99:.	0/0:147,0:148:99:.	0/0:180,0:181:99:.	1/1:0,104:105:99:.	0/0:178,0:178:99:.	0/0:71,0:72:99:.	0/0:307,0:307:99:.	0/0:300,0:301:99:.	0/0:273,0:274:99:.	0/0:61,0:62:99:.	0/1:78,73:151:99:.	0/0:273,0:273:99:.	0/0:173,0:173:99:.	0/0:239,0:239:99:.	0/1:95,122:217:99:.	0/0:108,0:108:99:.
BVG_C01.2	1893	.	T	C	3266.91	PASS	AC=11;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:294,0:295:99:.	0/1:73,73:146:99:.	0/0:285,0:286:99:.	0/1:129,127:256:99:.	0/0:207,0:208:99:.	0/1:147,131:278:99:.	0/0:168,0:168:99:.	0/0:110,0:111:99:.	0/0:188,0:189:99:.	0/1:161,132:293:99:.	0/0:128,0:128:99:.	0/0:136,0:137:99:.	0/1:74,62:136:99:.	0/0:78,0:78:99:.	0/1:115,127:242:99:.	0/0:181,0:181:99:.	0/0:242,0:242:99:.	0/1:34,44:78:99:.	0/1:85,109:194:99:.	0/0:66,0:66:99:.	0/1:120,127:247:99:.	0/0:268,0:269:99:.	0/1:83,91:174:99:.	0/1:53,42:95:99:.
BVG_C01.2	2018	.	T	C	3879.38	PASS	AC=2;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:65,0:66:99:.	0/0:143,0:143:99:.	0/0:91,0:91:99:.	0/0:218,0:219:99:.	0/0:85,0:85:99:.	1/1:0,168:169:99:.	0/0:96,0:96:99:.	0/0:273,0:274:99:.	0/0:133,0:133:99:.	0/0:174,0:174:99:.	0/0:306,0:307:99:.	0/0:302,0:303:99:.	0/0:233,0:234:99:.	0/0:179,0:180:99:.	0/0:131,0:132:99:.	0/0:161,0:161:99:.	0/0:85,0:86:99:.	0/0:268,0:268:99:.	0/0:217,0:218:99:.	0/0:279,0:280:99:.	0/0:104,0:104:99:.	0/0:182,0:183:99:.	0/0:188,0:189:99:.	0/0:73,0:74:99:.
BVG_C01.2	2126	.	AG	A	3033.36	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:227,0:227:99:.	0/0:251,0:252:99:.	0/0:150,0:151:99:.	0/0:270,0:271:99:.	0/0:124,0:125:99:.	0/0:301,0:302:99:.	0/1:122,102:224:99:.	0/0:276,0:276:99:.	0/0:178,0:179:99:.	0/0:140,0:141:99:.	0/0:175,0:176:99:.	0/0:266,0:267:99:.	0/0:146,0:147:99:.	0/0:221,0:222:99:.	0/0:245,0:246:99:.	0/0:147,0:147:99:.	0/0:279,0:280:99:.	0/0:306,0:307:99:.	0/0:301,0:302:99:.	0/0:190,0:190:99:.	0/0:193,0:193:99:.	0/0:107,0:108:99:.	0/0:296,0:297:99:.	0/0:130,0:130:99:.
BVG_C01.2	2412	.	TCAG	T	3129.20	PASS	AC=2;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:243,0:244:99:.	0/0:100,0:101:99:.	0/0:134,0:135:99:.	0/0:242,0:242:99:.	0/1:59,49:108:99:.	0/0:170,0:170:99:.	0/0:114,0:114:99:.	0/0:219,0:219:99:.	0/1:156,154:310:99:.	0/0:115,0:115:99:.	0/0:71,0:71:99:.	0/0:85,0:86:99:.	0/0:305,0:305:99:.	0/0:181,0:181:99:.	0/0:198,0:198:99:.	0/0:163,0:164:99:.	0/0:146,0:147:99:.	0/0:227,0:227:99:.	0/0:209,0:209:99:.	0/0:117,0:118:99:.	0/0:57,0:58:99:.	0/0:160,0:161:99:.	0/0:276,0:277:99:.	0/0:279,0:279:99:.
BVG_C01.2	2466	.	A	G	3011.43	PASS	AC=5;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:197,0:198:99:.	0/0:304,0:304:99:.	0/1:96,102:198:99:.	0/1:43,39:82:99:.	0/0:188,0:189:99:.	0/0:300,0:301:99:.	0/0:302,0:303:99:.	0/0:267,0:267:99:.	0/0:164,0:165:99:.	0/0:265,0:266:99:.	0/1:97,80:177:99:.	0/0:209,0:210:99:.	0/0:201,0:202:99:.	0/1:164,139:303:99:.	0/0:92,0:92:99:.	0/0:147,0:147:99:.	0/0:155,0:155:99:.	0/0:141,0:141:99:.	0/0:140,0:141:99:.	0/0:166,0:167:99:.	0/0:308,0:308:99:.	0/0:183,0:184:99:.	0/1:78,102:180:99:.	0/0:154,0:155:99:.
BVG_C01.2	2526	.	C	T,A	4051.55	PASS	AC=3,2;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:291,0,0:291:99:.	0/1:102,108,0:210:99:.	0/0:246,0,0:247:99:.	0/0:184,0,0:185:99:.	0/0:164,0,0:164:99:.	0/0:138,0,0:139:99:.	0/0:182,0,0:183:99:.	0/0:93,0,0:94:99:.	0/1:35,29,0:64:99:.	0/0:216,0,0:217:99:.	0/0:119,0,0:120:99:.	0/0:68,0,0:68:99:.	0/0:268,0,0:269:99:.	0/2:31,0,30:61:99:.	0/0:200,0,0:201:99:.	0/0:119,0,0:120:99:.	0/0:258,0,0:258:99:.	0/0:119,0,0:120:99:.	0/0:126,0,0:126:99:.	1/2:0,104,138:242:99:.	0/0:132,0,0:133:99:.	0/0:212,0,0:213:99:.	0/0:190,0,0:190:99:.	0/0:62,0,0:62:99:.
BVG_C02.2	797	.	G	A	1528.63	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:193,0:194:99:.	0/0:214,0:215:99:.	0/0:245,0:245:99:.	0/0:175,0:176:99:.	0/0:150,0:150:99:.	0/0:67,0:67:99:.	0/0:121,0:122:99:.	0/0:233,0:233:99:.	0/0:285,0:285:99:.	0/0:60,0:61:99:.	0/0:256,0:257:99:.	0/0:209,0:210:99:.	0/0:276,0:277:99:.	0/1:92,87:179:99:.	0/0:276,0:276:99:.	0/0:287,0:288:99:.	0/0:177,0:177:99:.	0/0:135,0:135:99:.	0/0:234,0:235:99:.	0/0:206,0:207:99:.	0/0:222,0:223:99:.	0/0:290,0:291:99:.	0/0:94,0:94:99:.	0/0:179,0:180:99:.
BVG_C02.2	816	.	AC	A	38.59	LowQual	AC=2;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:195,0:195:25:.	0/0:207,0:207:14:.	0/1:217,28:245:14:.	0/0:260,0:260:12:.	0/0:142,0:143:14:.	0/0:160,0:161:13:.	0/0:89,0:89:19:.	0/0:215,0:215:16:.	0/0:131,0:132:16:.	0/0:104,0:104:25:.	0/0:263,0:263:14:.	0/1:193,24:217:29:.	0/0:84,0:85:14:.	0/0:129,0:129:30:.	0/0:205,0:205:24:.	0/0:282,0:282:12:.	0/0:168,0:168:22:.	0/0:232,0:233:27:.	0/0:147,0:148:13:.	0/0:92,0:93:16:.	0/0:202,0:203:29:.	0/0:198,0:198:20:.	0/0:74,0:74:20:.	0/0:270,0:271:28:.
BVG_C02.2	871	.	G	A	4104.89	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:264,0:264:99:.	0/0:278,0:279:99:.	0/0:173,0:174:99:.	0/0:103,0:103:99:.	0/0:240,0:240:99:.	0/0:224,0:225:99:.	0/0:79,0:79:99:.	0/0:81,0:81:99:.	0/0:186,0:187:99:.	0/0:118,0:119:99:.	0/0:281,0:282:99:.	0/0:179,0:180:99:.	0/0:85,0:85:99:.	0/0:195,0:196:99:.	0/0:71,0:71:99:.	0/0:298,0:299:99:.	0/0:232,0:232:99:.	0/0:249,0:249:99:.	0/0:78,0:79:99:.	0/0:268,0:268:99:.	0/1:44,49:93:99:.	0/0:153,0:154:99:.	0/0:271,0:271:99:.	0/0:131,0:132:99:.
BVG_C02.2	1936	.	AGGA	AGA	3934.66	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:237,0:238:99:.	0/0:260,0:261:99:.	0/0:154,0:154:99:.	0/0:242,0:243:99:.	0/0:222,0:223:99:.	0/0:262,0:263:99:.	0/0:303,0:304:99:.	0/0:190,0:190:99:.	0/0:209,0:209:99:.	0/0:247,0:247:99:.	0/0:159,0:159:99:.	0/0:82,0:82:99:.	0/0:66,0:66:99:.	0/0:109,0:109:99:.	0/0:67,0:68:99:.	0/0:284,0:285:99:.	0/0:226,0:227:99:.	0/0:57,0:58:99:.	0/0:177,0:178:99:.	0/0:284,0:285:99:.	0/1:71,69:140:99:.	0/0:83,0:83:99:.	0/0:97,0:97:99:.	0/0:75,0:76:99:.
BVG_C02.2	2000	.	A	G	3699.84	PASS	AC=8;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:279,0:280:99:.	1/1:0,95:96:99:.	0/0:85,0:86:99:.	0/0:267,0:267:99:.	0/0:249,0:250:99:.	0/0:230,0:230:99:.	0/0:65,0:66:99:.	0/1:162,125:287:99:.	0/1:137,157:294:99:.	0/0:138,0:138:99:.	0/0:234,0:234:99:.	0/0:229,0:230:99:.	0/0:178,0:178:99:.	0/0:87,0:88:99:.	0/1:67,65:132:99:.	0/0:119,0:119:99:.	0/0:66,0:66:99:.	0/0:240,0:240:99:.	0/1:110,95:205:99:.	0/1:38,40:78:99:.	0/0:290,0:291:99:.	0/0:231,0:232:99:.	0/0:104,0:105:99:.	0/1:80,70:150:99:.
BVG_C02.2	2710	.	G	A	3177.57	PASS	AC=2;AN=46;CALLER=HC	GT:AD:DP:GQ:PS	0/0:240,0:241:99:.	0/1:46,53:99:99:.	0/0:102,0:102:99:.	0/0:298,0:298:99:.	0/0:222,0:223:99:.	0/0:242,0:243:99:.	0/0:58,0:59:99:.	0/0:72,0:73:99:.	0/0:256,0:257:99:.	0/0:101,0:101:99:.	0/0:65,0:66:99:.	0/0:298,0:298:99:.	./.:0,1:1:.:.	0/0:241,0:241:99:.	0/0:117,0:118:99:.	0/0:80,0:81:99:.	1|0:37,34:71:99:2710	0/0:222,0:222:99:.	0/0:184,0:185:99:.	0/0:258,0:258:99:.	0/0:69,0:70:99:.	0/0:270,0:271:99:.	0/0:171,0:172:99:.	0/0:221,0:221:99:.
BVG_C02.2	3246	.	ATTC	A	3722.82	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:301,0:301:99:.	0/0:102,0:103:99:.	0/0:106,0:106:99:.	0/0:78,0:79:99:.	0/0:260,0:260:99:.	0/0:80,0:80:99:.	0/0:211,0:211:99:.	0/1:130,147:277:99:.	0/0:217,0:217:99:.	0/0:169,0:170:99:.	0/1:93,89:182:99:.	0/0:253,0:254:99:.	0/0:191,0:191:99:.	0/0:243,0:243:99:.	0/0:290,0:291:99:.	0/0:233,0:234:99:.	0|1:130,156:286:99:3246	0/0:115,0:115:99:.	0/0:92,0:93:99:.	0/0:181,0:181:99:.	0/0:256,0:257:99:.	0/0:266,0:267:99:.	0/0:138,0:138:99:.	0/0:91,0:91:99:.
BVG_C02.2	3378	.	T	C	2181.55	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:236,0:236:99:.	0/0:261,0:262:99:.	0/0:305,0:305:99:.	0/0:128,0:128:99:.	0/0:184,0:184:99:.	0/0:70,0:70:99:.	0/0:260,0:261:99:.	0/0:282,0:283:99:.	0/0:284,0:284:99:.	0/0:75,0:76:99:.	0/0:253,0:254:99:.	0/0:155,0:155:99:.	0/0:286,0:287:99:.	0/0:225,0:225:99:.	0/0:205,0:205:99:.	0/0:171,0:171:99:.	0/0:267,0:267:99:.	0/0:244,0:244:99:.	0/1:121,116:237:99:.	0/0:84,0:85:99:.	0/0:201,0:201:99:.	0/0:140,0:140:99:.	0/0:136,0:136:99:.	0/0:92,0:93:99:.
BVG_C02.2	3994	.	G	GT	2281.29	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:139,0:140:99:.	0/0:66,0:66:99:.	0/0:196,0:196:99:.	0/1:36,29:65:99:.	0/0:306,0:306:99:.	0/0:268,0:269:99:.	0/0:168,0:169:99:.	0/0:301,0:301:99:.	0/0:116,0:117:99:.	0/0:89,0:90:99:.	0/0:108,0:109:99:.	0/0:149,0:149:99:.	0/0:99,0:99:99:.	0/0:244,0:244:99:.	0/0:126,0:126:99:.	1/1:0,219:219:99:.	0/0:171,0:172:99:.	0/0:260,0:261:99:.	0/0:87,0:88:99:.	0/0:138,0:139:99:.	0/0:292,0:292:99:.	0/0:175,0:176:99:.	0/0:100,0:101:99:.	0/0:70,0:70:99:.
BVG_C03.3	866	.	G	A	2414.54	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:305,0:306:99:.	0/0:210,0:210:99:.	0/0:84,0:84:99:.	0/0:265,0:266:99:.	0/0:233,0:233:99:.	0/0:111,0:111:99:.	0/0:66,0:66:99:.	0/0:180,0:181:99:.	0/0:157,0:158:99:.	0/0:113,0:113:99:.	0/1:58,70:128:99:.	0/1:66,69:135:99:.	0/0:149,0:149:99:.	0/0:150,0:151:99:.	0/0:265,0:265:99:.	0/0:266,0:266:99:.	0/0:215,0:216:99:.	0/0:159,0:160:99:.	0/0:94,0:94:99:.	0/0:270,0:270:99:.	0/0:182,0:183:99:.	0/0:67,0:67:99:.	0/0:100,0:101:99:.	0/1:39,44:83:99:.
BVG_C03.3	1627	.	C	CCTG	1455.13	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:293,0:293:99:.	0/0:260,0:261:99:.	0/0:179,0:180:99:.	0/0:278,0:278:99:.	0/0:262,0:262:99:.	0/0:154,0:154:99:.	0/0:84,0:84:99:.	0/0:265,0:266:99:.	0/0:62,0:63:99:.	0/0:231,0:231:99:.	0/0:213,0:214:99:.	0/0:188,0:189:99:.	0/0:185,0:186:99:.	0/0:196,0:197:99:.	0/0:173,0:173:99:.	0/0:195,0:195:99:.	0/0:261,0:262:99:.	0/0:150,0:150:99:.	0/0:231,0:231:99:.	0/0:129,0:130:99:.	0/0:77,0:77:99:.	0/1:37,43:80:99:.	0/0:213,0:214:99:.	0/0:136,0:136:99:.
BVG_C03.3	1777	.	G	A	1428.97	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:241,0:241:99:.	0/0:76,0:76:99:.	0/0:250,0:250:99:.	0/0:228,0:229:99:.	0/0:286,0:287:99:.	1/1:0,234:234:99:.	0/0:181,0:181:99:.	0/0:287,0:287:99:.	0/0:118,0:119:99:.	0/0:306,0:307:99:.	0/0:158,0:158:99:.	0/0:228,0:229:99:.	0/0:154,0:154:99:.	0/0:250,0:250:99:.	0/1:138,153:291:99:.	0/0:139,0:140:99:.	0/0:140,0:140:99:.	0/0:272,0:273:99:.	0/0:121,0:121:99:.	0/0:111,0:112:99:.	0/0:135,0:136:99:.	0/0:262,0:262:99:.	0/0:287,0:287:99:.	0/0:76,0:77:99:.
BVG_C03.3	1804	.	G	A	3307.98	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:115,0:115:99:.	0/0:202,0:203:99:.	0/0:164,0:164:99:.	0/0:165,0:166:99:.	0/0:193,0:193:99:.	0/0:134,0:135:99:.	0/0:129,0:129:99:.	0/0:211,0:212:99:.	0/0:104,0:105:99:.	0/1:36,29:65:99:.	0/0:133,0:133:99:.	0/0:169,0:169:99:.	0/0:141,0:141:99:.	0/0:222,0:223:99:.	0/0:244,0:244:99:.	0/0:72,0:73:99:.	0/0:93,0:93:99:.	1/1:0,139:139:99:.	0/0:274,0:275:99:.	0/0:222,0:223:99:.	0/0:295,0:295:99:.	0/0:285,0:286:99:.	0/0:273,0:273:99:.	0/0:58,0:58:99:.
BVG_C03.3	2157	.	AGCTCACGTAT	A	2948.40	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:86,0:86:99:.	0/0:143,0:143:99:.	0/0:152,0:152:99:.	0/0:204,0:205:99:.	0/0:245,0:246:99:.	0/0:266,0:266:99:.	0/0:240,0:240:99:.	0/0:151,0:151:99:.	0/1:149,117:266:99:.	0/0:109,0:110:99:.	0/0:153,0:153:99:.	0/0:175,0:175:99:.	0/0:119,0:120:99:.	0/0:298,0:299:99:.	0/0:154,0:154:99:.	0/0:87,0:88:99:.	0/0:91,0:91:99:.	0/0:183,0:184:99:.	0/0:303,0:304:99:.	0/0:299,0:299:99:.	0/0:182,0:183:99:.	0/0:62,0:62:99:.	0/0:264,0:265:99:.	0/0:148,0:148:99:.
BVG_C03.3	2518	.	A	G	3888.26	PASS	AC=5;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:155,0:155:99:.	0/0:131,0:132:99:.	0/0:222,0:222:99:.	0/1:114,91:205:99:.	0/0:161,0:162:99:.	0/0:299,0:299:99:.	0/0:189,0:190:99:.	0/1:38,32:70:99:.	0/0:310,0:310:99:.	0/0:127,0:127:99:.	0/0:94,0:95:99:.	0/0:305,0:305:99:.	1/1:0,198:199:99:.	0/0:168,0:168:99:.	0/0:195,0:196:99:.	0/0:277,0:277:99:.	0/0:80,0:81:99:.	0/0:149,0:149:99:.	0/0:265,0:265:99:.	0/1:27,32:59:99:.	0/0:93,0:94:99:.	0/0:265,0:265:99:.	0/0:62,0:63:99:.	0/0:200,0:201:99:.
BVG_C03.3	3322	.	A	G	4034.86	PASS	AC=5;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/1:139,141:280:99:.	0/0:71,0:71:99:.	0/0:106,0:107:99:.	0/0:60,0:61:99:.	0/0:190,0:190:99:.	0/1:160,142:302:99:.	0/0:301,0:302:99:.	0/0:188,0:188:99:.	0/0:71,0:71:99:.	0/1:73,85:158:99:.	0/1:95,91:186:99:.	0/0:209,0:209:99:.	0/0:113,0:113:99:.	0/0:164,0:165:99:.	0/0:264,0:265:99:.	0/0:291,0:292:99:.	0/0:61,0:61:99:.	0/0:285,0:286:99:.	0/0:94,0:95:99:.	0/0:257,0:257:99:.	0/0:166,0:166:99:.	0/0:152,0:152:99:.	0/1:81,77:158:99:.	0/0:127,0:127:99:.
BVG_C04.2	640	.	G	A	2174.78	PASS	AC=5;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:131,0:131:99:.	0/1:110,118:228:99:.	0/0:254,0:254:99:.	0/0:251,0:252:99:.	0/0:77,0:77:99:.	0/1:120,113:233:99:.	0/0:286,0:287:99:.	0/0:284,0:284:99:.	0/0:108,0:108:99:.	0/0:248,0:249:99:.	0/0:302,0:303:99:.	0/0:210,0:211:99:.	0/0:91,0:92:99:.	0/0:118,0:118:99:.	0/1:152,141:293:99:.	0/1:122,94:216:99:.	0/0:104,0:105:99:.	0/0:78,0:79:99:.	0/0:90,0:91:99:.	0/0:143,0:143:99:.	0/0:95,0:96:99:.	0/0:190,0:190:99:.	0/0:130,0:130:99:.	0/1:41,44:85:99:.
BVG_C04.2	1058	.	CT	C	1812.46	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:151,0:152:99:.	0/0:197,0:198:99:.	0/0:305,0:305:99:.	0/0:305,0:305:99:.	0/1:71,54:125:99:.	0/0:60,0:61:99:.	0/0:92,0:92:99:.	0/0:181,0:181:99:.	0/0:60,0:60:99:.	0/0:255,0:255:99:.	0/0:165,0:165:99:.	0/0:187,0:187:99:.	0/0:259,0:260:99:.	0/0:72,0:72:99:.	0/0:66,0:67:99:.	0/0:283,0:284:99:.	0/0:256,0:256:99:.	0/0:199,0:200:99:.	0/0:169,0:170:99:.	0/0:84,0:84:99:.	0/0:293,0:294:99:.	0/0:202,0:203:99:.	0/0:239,0:240:99:.	0/0:309,0:310:99:.
BVG_C04.2	1172	.	G	GC	1532.77	PASS	AC=48;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	1/1:0,100:100:99:.	1/1:0,222:223:99:.	1/1:0,72:72:99:.	1/1:0,192:193:99:.	1/1:0,82:83:99:.	1/1:0,266:267:99:.	1/1:0,269:270:99:.	1/1:0,92:93:99:.	1/1:0,147:147:99:.	1/1:0,184:184:99:.	1/1:0,202:202:99:.	1/1:0,202:203:99:.	1/1:0,68:68:99:.	1/1:0,247:247:99:.	1/1:0,86:87:99:.	1/1:0,284:284:99:.	1/1:0,152:153:99:.	1/1:0,124:125:99:.	1/1:0,181:181:99:.	1/1:0,247:247:99:.	1/1:0,124:125:99:.	1/1:0,270:270:99:.	1/1:0,217:218:99:.	1/1:0,157:157:99:.
BVG_C04.2	2101	.	T	C	2782.06	PASS	AC=6;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:119,0:120:99:.	0/0:208,0:209:99:.	0/0:292,0:292:99:.	0/0:210,0:210:99:.	0/0:202,0:202:99:.	0/0:287,0:288:99:.	0/0:201,0:201:99:.	0/0:59,0:60:99:.	0/1:33,36:69:99:.	0/0:213,0:214:99:.	0/0:230,0:230:99:.	0/1:31,33:64:99:.	0/1:45,43:88:99:.	0/0:192,0:193:99:.	0/1:105,109:214:99:.	0/0:195,0:195:99:.	0/0:238,0:238:99:.	0/0:242,0:242:99:.	0/0:68,0:68:99:.	0/1:122,119:241:99:.	0/0:224,0:224:99:.	0/1:145,157:302:99:.	0/0:272,0:273:99:.	0/0:87,0:88:99:.
BVG_C04.2	2170	.	G	T	3262.19	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:123,0:124:99:.	0/0:133,0:134:99:.	0/0:57,0:58:99:.	0/0:189,0:190:99:.	0/0:176,0:177:99:.	0/0:97,0:97:99:.	0/0:298,0:299:99:.	0/0:138,0:138:99:.	0/0:175,0:175:99:.	0/0:95,0:96:99:.	0/1:37,41:78:99:.	0/0:169,0:170:99:.	0/0:102,0:102:99:.	0/0:92,0:93:99:.	0/0:100,0:101:99:.	0/0:296,0:297:99:.	0/0:291,0:291:99:.	0/0:94,0:95:99:.	0/0:125,0:126:99:.	0/0:186,0:186:99:.	0/0:200,0:200:99:.	0/0:227,0:227:99:.	0/0:164,0:165:99:.	0/0:270,0:271:99:.
BVG_C04.2	2578	.	A	G	1501.56	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:85,0:85:99:.	0/0:123,0:124:99:.	0/0:148,0:149:99:.	0/1:88,94:182:99:.	0/0:222,0:222:99:.	0/0:302,0:302:99:.	0/0:234,0:234:99:.	0/0:144,0:144:99:.	0/0:83,0:84:99:.	0/0:274,0:274:99:.	0/0:69,0:70:99:.	0/0:101,0:102:99:.	0/0:242,0:243:99:.	0/0:82,0:83:99:.	0/0:276,0:277:99:.	0/0:283,0:283:99:.	0/0:137,0:137:99:.	0/0:131,0:132:99:.	0/0:162,0:163:99:.	0/0:74,0:74:99:.	0/0:135,0:135:99:.	0/0:104,0:104:99:.	0/0:299,0:299:99:.	0/0:259,0:260:99:.
BVG_C04.2	2674	.	C	T	777.96	PASS	AC=2;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/1:92,72:164:99:.	0/0:165,0:165:99:.	0/0:297,0:298:99:.	0/0:224,0:224:99:.	0/0:231,0:232:99:.	0/0:295,0:296:99:.	0/0:300,0:300:99:.	0/0:176,0:177:99:.	0/0:84,0:84:99:.	0/0:254,0:254:99:.	0/0:87,0:87:99:.	0/0:78,0:79:99:.	0/1:94,75:169:99:.	0/0:135,0:136:99:.	0/0:306,0:307:99:.	0/0:68,0:68:99:.	0/0:283,0:283:99:.	0/0:155,0:155:99:.	0/0:293,0:293:99:.	0/0:141,0:141:99:.	0/0:92,0:93:99:.	0/0:70,0:71:99:.	0/0:135,0:136:99:.	0/0:198,0:199:99:.
BVG_C04.2	2783	.	G	A	1465.41	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:247,0:248:99:.	0/1:88,86:174:99:.	0/0:252,0:252:99:.	0/0:92,0:92:99:.	0/0:175,0:175:99:.	0/0:171,0:171:99:.	0/0:92,0:92:99:.	0/0:100,0:100:99:.	0/0:241,0:242:99:.	0/0:122,0:123:99:.	0/0:277,0:277:99:.	0/0:262,0:263:99:.	0/0:83,0:84:99:.	0/0:205,0:206:99:.	0/0:217,0:218:99:.	0/0:236,0:236:99:.	0/0:196,0:196:99:.	0/0:110,0:110:99:.	0/0:143,0:144:99:.	0/0:220,0:221:99:.	0/0:280,0:281:99:.	0/0:211,0:212:99:.	1/1:0,71:72:99:.	0/0:91,0:92:99:.
BVG_C04.2	3320	.	A	G	1503.94	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:152,0:152:99:.	0/0:132,0:132:99:.	0/0:251,0:251:99:.	0/0:57,0:58:99:.	0/0:299,0:299:99:.	0/0:136,0:137:99:.	0/0:226,0:227:99:.	0/0:164,0:165:99:.	0/0:144,0:145:99:.	0/0:240,0:240:99:.	0/0:97,0:98:99:.	0/1:128,96:224:99:.	0/0:259,0:260:99:.	0/0:254,0:255:99:.	0/1:141,131:272:99:.	0/0:116,0:116:99:.	0/1:78,102:180:99:.	0/0:246,0:246:99:.	0/0:101,0:101:99:.	0/0:276,0:276:99:.	0/0:227,0:228:99:.	0/0:224,0:224:99:.	0/0:155,0:156:99:.	0/0:223,0:223:99:.
BVG_C05.2	1397	.	C	T	2846.18	PASS	AC=3;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:293,0:293:99:.	0/0:110,0:110:99:.	0/0:206,0:206:99:.	0/0:247,0:248:99:.	0/0:168,0:169:99:.	0/0:115,0:115:99:.	0/0:152,0:153:99:.	0/0:258,0:258:99:.	0/0:285,0:286:99:.	0/0:193,0:193:99:.	0/1:48,47:95:99:.	0/0:176,0:176:99:.	0/0:106,0:106:99:.	0/0:85,0:85:99:.	0/0:174,0:175:99:.	0/0:287,0:288:99:.	0/0:179,0:180:99:.	0/0:191,0:191:99:.	0/0:63,0:64:99:.	0/0:271,0:271:99:.	0/0:62,0:63:99:.	0/0:186,0:186:99:.	1/1:0,305:305:99:.	0/0:235,0:236:99:.
BVG_C05.2	1825	.	CA	C	1147.71	PASS	AC=1;AN=48;CALLER=HC	GT:AD:DP:GQ:PS	0/0:193,0:194:99:.	0/0:285,0:285:99:.	0/0:102,0:102:99:.	0/0:159,0:159:99:.	0/0:65,0:66:99:.	0/0:71,0:72:99:.	0/0:105,0:106:99:.	0/0:158,0:158:99:.	0/0:255,0:255:99:.	0/0:285,0:286:99:.	0/0:234,0:234:99:.	0/0:113,0:113:99:.	0/0:160,0:161:99:.	0/0:94,0:95:99:.	0/0:303,0:303:99:.	0/0:127,0:128:99:.	0/0:192,0:192:99:.	0/0:234,0:235:99:.	0/0:253,0:253:99:.	0|1:150,130:280:99:1825	0/0:165,0:166:99:.	0/0:267,0:268:99:.	0/0:245,0:245:99:.	0/0:108,0:109:99:.

… (the rest is in the original file)
```

## certificate\_log\_2610.xlsx

[Open the file](inputs/certificate_log_2610.xlsx) · Excel workbook, 16 KB

**Sheet: Batch 2610**

| Certificate log, batch 2610 (Recessive Panel 8) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 24 dogs x 8 loci. One certificate per dog per locus. Run 29 Sep 2026, released 5 to 8 Oct 2026. |   |   |   |   |   |   |   |   |   |   |
| Certificate | Dog ID | Call name | Breed | Sex | Locus | Reference | Variants named on certificate | Result on certificate | Named by | Released |
| C26-20417 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-01 | BVG\_T01.2 | c.241-87A&gt;G p.(=) het | Clear | VarName | 2026-10-05 |
| C26-20418 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-02 | BVG\_T02.1 | none | Clear | KS | 2026-10-05 |
| C26-20419 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-03 | BVG\_T03.2 | c.76T&gt;C p.(Leu26=) het | Clear | HC | 2026-10-05 |
| C26-20420 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-04 | BVG\_T04.1 | c.645C&gt;T p.(Ile215=) het | Clear | VarName | 2026-10-05 |
| C26-20421 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-05 | BVG\_T05.3 | c.628A&gt;G p.(Lys210Glu) het | Clear | KS | 2026-10-05 |
| C26-20422 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-06 | BVG\_T06.2 | none | Clear | VarName | 2026-10-05 |
| C26-20423 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-07 | BVG\_MT.1 | none | Not detected | VarName | 2026-10-05 |
| C26-20424 | D26-40112 | Rooster | German Shorthaired Pointer | M | BV-08 | BVG\_T08.2 | c.230\_235dup p.(Asp77\_Ser78dup) het | Clear | KS | 2026-10-05 |
| C26-20425 | D26-40113 | Bandit | Australian Shepherd | M | BV-01 | BVG\_T01.2 | c.288T&gt;C p.(His96=) het; c.633C&gt;T p.(Tyr211=) het | Clear | VarName | 2026-10-05 |
| C26-20426 | D26-40113 | Bandit | Australian Shepherd | M | BV-02 | BVG\_T02.1 | c.571C&gt;T p.(Gln191\*) het; c.663T&gt;C p.(Leu221=) hom | Carrier | KS | 2026-10-05 |
| C26-20427 | D26-40113 | Bandit | Australian Shepherd | M | BV-03 | BVG\_T03.2 | none | Clear | KS | 2026-10-05 |
| C26-20428 | D26-40113 | Bandit | Australian Shepherd | M | BV-04 | BVG\_T04.1 | c.754G&gt;A p.(Ala252Thr) het; c.87G&gt;A p.(Lys29=) het | Clear | VarName | 2026-10-05 |
| C26-20429 | D26-40113 | Bandit | Australian Shepherd | M | BV-05 | BVG\_T05.3 | c.113+61A&gt;G p.(=) hom; c.628A&gt;G p.(Lys210Glu) hom | Clear | HC | 2026-10-05 |
| C26-20430 | D26-40113 | Bandit | Australian Shepherd | M | BV-06 | BVG\_T06.2 | c.277C&gt;T p.(Arg93Trp) het; c.278G&gt;A p.(Arg93Gln) het | Clear | VarName | 2026-10-05 |
| C26-20431 | D26-40113 | Bandit | Australian Shepherd | M | BV-07 | BVG\_MT.1 | m.6337T&gt;C p.(=) | Not detected | VarName | 2026-10-05 |
| C26-20432 | D26-40113 | Bandit | Australian Shepherd | M | BV-08 | BVG\_T08.2 | none | Clear | KS | 2026-10-05 |
| C26-20433 | D26-40119 | Juniper | Labrador Retriever | F | BV-01 | BVG\_T01.2 | c.-22+1G&gt;A p.(=) het; c.573A&gt;G p.(Pro191=) het | Clear | VarName | 2026-10-05 |
| C26-20434 | D26-40119 | Juniper | Labrador Retriever | F | BV-02 | BVG\_T02.1 | none | Clear | KS | 2026-10-05 |
| C26-20435 | D26-40119 | Juniper | Labrador Retriever | F | BV-03 | BVG\_T03.2 | none | Clear | HC | 2026-10-05 |
| C26-20436 | D26-40119 | Juniper | Labrador Retriever | F | BV-04 | BVG\_T04.1 | none | Clear | VarName | 2026-10-05 |
| C26-20437 | D26-40119 | Juniper | Labrador Retriever | F | BV-05 | BVG\_T05.3 | c.628A&gt;G p.(Lys210Glu) het | Clear | KS | 2026-10-05 |
| C26-20438 | D26-40119 | Juniper | Labrador Retriever | F | BV-06 | BVG\_T06.2 | none | Clear | VarName | 2026-10-05 |
| C26-20439 | D26-40119 | Juniper | Labrador Retriever | F | BV-07 | BVG\_MT.1 | m.5448G&gt;A p.(Trp59\*) | Detected | VarName | 2026-10-05 |
| C26-20440 | D26-40119 | Juniper | Labrador Retriever | F | BV-08 | BVG\_T08.2 | c.414C&gt;T p.(Cys138=) het | Clear | HC | 2026-10-05 |
| C26-20441 | D26-40126 | Otis | Labrador Retriever | M | BV-01 | BVG\_T01.2 | c.288T&gt;C p.(His96=) het; c.573A&gt;G p.(Pro191=) het | Clear | VarName | 2026-10-05 |
| C26-20442 | D26-40126 | Otis | Labrador Retriever | M | BV-02 | BVG\_T02.1 | c.203dupA p.(Asn68Lysfs\*18) het | Carrier | KS | 2026-10-05 |
| C26-20443 | D26-40126 | Otis | Labrador Retriever | M | BV-03 | BVG\_T03.2 | c.145-133T&gt;C p.(=) het | Clear | KS | 2026-10-05 |
| C26-20444 | D26-40126 | Otis | Labrador Retriever | M | BV-04 | BVG\_T04.1 | c.596-47A&gt;G p.(=) het | Clear | VarName | 2026-10-05 |
| C26-20445 | D26-40126 | Otis | Labrador Retriever | M | BV-05 | BVG\_T05.3 | c.628A&gt;G p.(Lys210Glu) hom | Clear | HC | 2026-10-05 |
| C26-20446 | D26-40126 | Otis | Labrador Retriever | M | BV-06 | BVG\_T06.2 | c.277C&gt;T p.(Arg93Trp) het; c.278G&gt;A p.(Arg93Gln) het; c.717G&gt;A p.(Lys239=) het | Clear | VarName | 2026-10-05 |
| C26-20447 | D26-40126 | Otis | Labrador Retriever | M | BV-07 | BVG\_MT.1 | none | Not detected | VarName | 2026-10-05 |
| C26-20448 | D26-40126 | Otis | Labrador Retriever | M | BV-08 | BVG\_T08.2 | none | Clear | HC | 2026-10-05 |
| C26-20449 | D26-40131 | Clementine | Boykin Spaniel | F | BV-01 | BVG\_T01.2 | c.523-3\_523-1del p.? het | Carrier | VarName | 2026-10-05 |
| C26-20450 | D26-40131 | Clementine | Boykin Spaniel | F | BV-02 | BVG\_T02.1 | none | Clear | HC | 2026-10-05 |
| C26-20451 | D26-40131 | Clementine | Boykin Spaniel | F | BV-03 | BVG\_T03.2 | none | Clear | KS | 2026-10-05 |
| C26-20452 | D26-40131 | Clementine | Boykin Spaniel | F | BV-04 | BVG\_T04.1 | c.187del p.(Tyr63Thrfs\*32) het | Carrier | VarName | 2026-10-05 |
| C26-20453 | D26-40131 | Clementine | Boykin Spaniel | F | BV-05 | BVG\_T05.3 | c.204C&gt;T p.(Thr68=) het; c.628A&gt;G p.(Lys210Glu) hom | Clear | HC | 2026-10-05 |
| C26-20454 | D26-40131 | Clementine | Boykin Spaniel | F | BV-06 | BVG\_T06.2 | none | Clear | VarName | 2026-10-05 |
| C26-20455 | D26-40131 | Clementine | Boykin Spaniel | F | BV-07 | BVG\_MT.1 | m.5883A&gt;G p.(Ile204Met) | Not detected | VarName | 2026-10-05 |
| C26-20456 | D26-40131 | Clementine | Boykin Spaniel | F | BV-08 | BVG\_T08.2 | c.543G&gt;A p.(Lys181=) het | Clear | KS | 2026-10-05 |
| C26-20457 | D26-40138 | Maple | Golden Retriever | F | BV-01 | BVG\_T01.2 | c.241-87A&gt;G p.(=) het; c.288T&gt;C p.(His96=) het; c.413T&gt;C p.(Met138Thr) hom | Clear | VarName | 2026-10-05 |
| C26-20458 | D26-40138 | Maple | Golden Retriever | F | BV-02 | BVG\_T02.1 | none | Clear | KS | 2026-10-05 |
| C26-20459 | D26-40138 | Maple | Golden Retriever | F | BV-03 | BVG\_T03.2 | c.412C&gt;T p.(Arg138Trp) hom; c.76T&gt;C p.(Leu26=) het | Clear | HC | 2026-10-05 |
| C26-20460 | D26-40138 | Maple | Golden Retriever | F | BV-04 | BVG\_T04.1 | c.87G&gt;A p.(Lys29=) het | Clear | VarName | 2026-10-05 |
| C26-20461 | D26-40138 | Maple | Golden Retriever | F | BV-05 | BVG\_T05.3 | c.628A&gt;G p.(Lys210Glu) hom | Clear | KS | 2026-10-05 |
| C26-20462 | D26-40138 | Maple | Golden Retriever | F | BV-06 | BVG\_T06.2 | c.277C&gt;T p.(Arg93Trp) het; c.278G&gt;A p.(Arg93Gln) het; c.717G&gt;A p.(Lys239=) het | Clear | VarName | 2026-10-05 |
| C26-20463 | D26-40138 | Maple | Golden Retriever | F | BV-07 | BVG\_MT.1 | m.5883A&gt;G p.(Ile204Met) | Not detected | VarName | 2026-10-05 |
| C26-20464 | D26-40138 | Maple | Golden Retriever | F | BV-08 | BVG\_T08.2 | c.\*45A&gt;G p.(=) het | Clear | HC | 2026-10-05 |
| C26-20465 | D26-40140 | Duchess | Boxer | F | BV-01 | BVG\_T01.2 | c.522del p.(Lys174Asnfs\*34) het | Carrier | VarName | 2026-10-06 |
| C26-20466 | D26-40140 | Duchess | Boxer | F | BV-02 | BVG\_T02.1 | none | Clear | KS | 2026-10-06 |
| C26-20467 | D26-40140 | Duchess | Boxer | F | BV-03 | BVG\_T03.2 | none | Clear | KS | 2026-10-06 |
| C26-20468 | D26-40140 | Duchess | Boxer | F | BV-04 | BVG\_T04.1 | none | Clear | VarName | 2026-10-06 |
| C26-20469 | D26-40140 | Duchess | Boxer | F | BV-05 | BVG\_T05.3 | none | Clear | KS | 2026-10-06 |
| C26-20470 | D26-40140 | Duchess | Boxer | F | BV-06 | BVG\_T06.2 | c.430+36T&gt;C p.(=) het; c.717G&gt;A p.(Lys239=) het | Clear | VarName | 2026-10-06 |
| C26-20471 | D26-40140 | Duchess | Boxer | F | BV-07 | BVG\_MT.1 | none | Not detected | VarName | 2026-10-06 |
| C26-20472 | D26-40140 | Duchess | Boxer | F | BV-08 | BVG\_T08.2 | c.543G&gt;A p.(Lys181=) het; c.606\_608del p.(Lys202\_Asp203delinsAsn) het; c.860G&gt;A p.(Gly287Asp) het | Clear | KS | 2026-10-06 |
| C26-20473 | D26-40147 | Birch | Labrador Retriever | M | BV-01 | BVG\_T01.2 | none | Clear | VarName | 2026-10-06 |

… (135 more rows in the original file)

## fwd\_varname\_what\_everybody\_needs.eml

[Open the file](inputs/fwd_varname_what_everybody_needs.eml) · email, 3 KB

```
From: Deborah Wells <d.wells@blendonvetgen.com>
To: Linh Freeman <l.freeman@blendonvetgen.com>
Date: Tue, 13 Oct 2026 08:52:17 -0400
Subject: Fwd: VarName: what everybody needs from it

Linh, here is the thread I mentioned. Deborah

---------- Forwarded message ----------
From: Emma Sanchez <e.sanchez@blendonvetgen.com>
Date: Mon, 12 Oct 2026 16:20
To: Deborah Wells; Keith Simmons; Harold Cox; Jonathan Tran

Hi all,

From client services: the CSVs get opened in Excel before they go anywhere, so please keep it so a double click works.

Separately, I have five pairs from batch 2610 where the owners have told us about a litter. I'd like to be able to give each of them one clear answer.

  1. Scout over Fern. Booked for this Saturday, 17 October. Both owners have their certificates and are happy.
  2. Juniper to Birch. AI is booked for Thursday 22 October.
  3. Wren and Bandit. Planned for the weekend of 24 October.
  4. Clementine and Huck. They were both Carrier for BV-01 so I told the owner not to go ahead. She has cancelled and is very disappointed.
  5. Poppy to Otis, middle of November. Poppy is the dam and came back Detected on BV-07, so the owner is asking whether she should be bred at all.

Emma

---------- 
From: Harold Cox <h.cox@blendonvetgen.com>
Date: Mon, 12 Oct 2026 14:06
To: Keith Simmons; Deborah Wells; Jonathan Tran; Emma Sanchez

What I'd like for sign-off: click a line and see why it got that name. The sequence around the change, where the exon stops and the intron starts, reference over the dog's allele, and the amino acids underneath, reading the way the gene reads. At the moment I open IGV for every reverse-strand locus and count on my fingers. If I can do it from the page I'll sign from the page.

Harold

---------- 
From: Keith Simmons <k.simmons@blendonvetgen.com>
Date: Mon, 12 Oct 2026 11:31
To: Deborah Wells; Jonathan Tran; Harold Cox; Emma Sanchez

Three things from reporting.

If the page can't name a line, it has to say so where I can see it. In March a record went missing off the end and we only caught it because my count was one short.

From November the rush samples come through as single-dog VCFs. Same columns as the batch file but one sample, and the pipeline writes only the records where that dog differs from the contig. I'd like to use the same page for those.

And I'd rather the page did all eight loci badly than four loci well. Joking. Mostly.

Keith

---------- 
From: Jonathan Tran <j.tran@blendonvetgen.com>
Date: Mon, 12 Oct 2026 10:14
To: Deborah Wells
Cc: Keith Simmons; Harold Cox; Emma Sanchez

Deborah, on the IT side it's the same arrangement as before. One HTML file on the tools share, people double-click it. The review-room PCs run current Chrome and have no internet, and I'm not putting a web server in there. Nothing to install, nothing else sitting next to the file.

Jonathan
```

## panel\_annotation.gff3

[Open the file](inputs/panel_annotation.gff3) · GFF3 file, 13 KB

```
##gff-version 3
#!annotation-source BVG panel annotation, release 2026-08
#!contact l.montgomery@blendonvetgen.com
##sequence-region BVG_C01.2 1 4299
##sequence-region BVG_C02.2 1 4924
##sequence-region BVG_C03.3 1 3908
##sequence-region BVG_C04.2 1 4115
##sequence-region BVG_C05.2 1 4461
##sequence-region BVG_C06.2 1 3598
##sequence-region BVG_MT.1 1 16731
##sequence-region BVG_C08.1 1 4081
BVG_C01.2	BVG	gene	421	3919	.	+	.	ID=gene-BV-01;Name=BV-01;gene_biotype=protein_coding
BVG_C01.2	BVG	mRNA	421	3919	.	+	.	ID=rna-BVG_T01.2;Parent=gene-BV-01;transcript_id=BVG_T01.2
BVG_C01.2	BVG	exon	421	517	.	+	.	ID=exon-BVG_T01.2-1;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2
BVG_C01.2	BVG	exon	930	1190	.	+	.	ID=exon-BVG_T01.2-2;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2
BVG_C01.2	BVG	exon	1846	2127	.	+	.	ID=exon-BVG_T01.2-3;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2
BVG_C01.2	BVG	exon	2416	2703	.	+	.	ID=exon-BVG_T01.2-4;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2
BVG_C01.2	BVG	exon	3435	3919	.	+	.	ID=exon-BVG_T01.2-5;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2
BVG_C01.2	BVG	CDS	951	1190	.	+	0	ID=cds-BVG_T01.2;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2;transl_table=1
BVG_C01.2	BVG	CDS	1846	2127	.	+	0	ID=cds-BVG_T01.2;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2;transl_table=1
BVG_C01.2	BVG	CDS	2416	2703	.	+	0	ID=cds-BVG_T01.2;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2;transl_table=1
BVG_C01.2	BVG	CDS	3435	3683	.	+	0	ID=cds-BVG_T01.2;Parent=rna-BVG_T01.2;transcript_id=BVG_T01.2;transl_table=1
BVG_C01.2	splign	cDNA_match	421	517	97	+	.	ID=aln-BVG_T01.2;Target=BVG_T01.2 1 97 +;pct_identity_gap=100
BVG_C01.2	splign	cDNA_match	930	1190	261	+	.	ID=aln-BVG_T01.2;Target=BVG_T01.2 98 358 +;pct_identity_gap=100
BVG_C01.2	splign	cDNA_match	1846	2127	282	+	.	ID=aln-BVG_T01.2;Target=BVG_T01.2 359 640 +;pct_identity_gap=100
BVG_C01.2	splign	cDNA_match	2416	2703	288	+	.	ID=aln-BVG_T01.2;Target=BVG_T01.2 641 928 +;pct_identity_gap=100
BVG_C01.2	splign	cDNA_match	3435	3919	485	+	.	ID=aln-BVG_T01.2;Target=BVG_T01.2 929 1413 +;pct_identity_gap=100
BVG_C02.2	BVG	gene	381	4504	.	-	.	ID=gene-BV-02;Name=BV-02;gene_biotype=protein_coding
BVG_C02.2	BVG	mRNA	381	4504	.	-	.	ID=rna-BVG_T02.1;Parent=gene-BV-02;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	4335	4504	.	-	.	ID=exon-BVG_T02.1-1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	3917	4101	.	-	.	ID=exon-BVG_T02.1-2;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	3203	3376	.	-	.	ID=exon-BVG_T02.1-3;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	2641	2825	.	-	.	ID=exon-BVG_T02.1-4;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	1825	2022	.	-	.	ID=exon-BVG_T02.1-5;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	1356	1558	.	-	.	ID=exon-BVG_T02.1-6;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	exon	381	906	.	-	.	ID=exon-BVG_T02.1-7;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1
BVG_C02.2	BVG	CDS	4335	4430	.	-	0	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	BVG	CDS	3917	4101	.	-	0	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	BVG	CDS	3203	3376	.	-	1	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	BVG	CDS	2641	2825	.	-	1	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	BVG	CDS	1825	2022	.	-	2	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	BVG	CDS	1356	1558	.	-	2	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	BVG	CDS	691	906	.	-	0	ID=cds-BVG_T02.1;Parent=rna-BVG_T02.1;transcript_id=BVG_T02.1;transl_table=1
BVG_C02.2	splign	cDNA_match	4335	4504	170	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 1 170 +;pct_identity_gap=100
BVG_C02.2	splign	cDNA_match	3917	4101	185	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 171 355 +;pct_identity_gap=100
BVG_C02.2	splign	cDNA_match	3203	3376	174	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 356 529 +;pct_identity_gap=100
BVG_C02.2	splign	cDNA_match	2641	2825	185	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 530 714 +;pct_identity_gap=100
BVG_C02.2	splign	cDNA_match	1825	2022	198	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 715 912 +;pct_identity_gap=100
BVG_C02.2	splign	cDNA_match	1356	1558	203	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 913 1115 +;pct_identity_gap=100
BVG_C02.2	splign	cDNA_match	381	906	526	-	.	ID=aln-BVG_T02.1;Target=BVG_T02.1 1116 1641 +;pct_identity_gap=100
BVG_C03.3	BVG	gene	381	3488	.	-	.	ID=gene-BV-03;Name=BV-03;gene_biotype=protein_coding
BVG_C03.3	BVG	mRNA	381	3488	.	-	.	ID=rna-BVG_T03.2;Parent=gene-BV-03;transcript_id=BVG_T03.2
BVG_C03.3	BVG	exon	3254	3488	.	-	.	ID=exon-BVG_T03.2-1;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2
BVG_C03.3	BVG	exon	2164	2385	.	-	.	ID=exon-BVG_T03.2-2;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2
BVG_C03.3	BVG	exon	1586	1822	.	-	.	ID=exon-BVG_T03.2-3;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2
BVG_C03.3	BVG	exon	381	1073	.	-	.	ID=exon-BVG_T03.2-4;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2
BVG_C03.3	BVG	CDS	3254	3397	.	-	0	ID=cds-BVG_T03.2;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2;transl_table=1
BVG_C03.3	BVG	CDS	2164	2385	.	-	0	ID=cds-BVG_T03.2;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2;transl_table=1
BVG_C03.3	BVG	CDS	1586	1822	.	-	0	ID=cds-BVG_T03.2;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2;transl_table=1
BVG_C03.3	BVG	CDS	783	1073	.	-	0	ID=cds-BVG_T03.2;Parent=rna-BVG_T03.2;transcript_id=BVG_T03.2;transl_table=1
BVG_C03.3	splign	cDNA_match	3254	3488	235	-	.	ID=aln-BVG_T03.2;Target=BVG_T03.2 1 235 +;pct_identity_gap=100
BVG_C03.3	splign	cDNA_match	2164	2385	222	-	.	ID=aln-BVG_T03.2;Target=BVG_T03.2 236 457 +;pct_identity_gap=100
BVG_C03.3	splign	cDNA_match	1586	1822	237	-	.	ID=aln-BVG_T03.2;Target=BVG_T03.2 458 694 +;pct_identity_gap=100
BVG_C03.3	splign	cDNA_match	381	1073	693	-	.	ID=aln-BVG_T03.2;Target=BVG_T03.2 695 1387 +;pct_identity_gap=100
BVG_C04.2	BVG	gene	421	3735	.	+	.	ID=gene-BV-04;Name=BV-04;gene_biotype=protein_coding
BVG_C04.2	BVG	mRNA	421	3735	.	+	.	ID=rna-BVG_T04.1;Parent=gene-BV-04;transcript_id=BVG_T04.1
BVG_C04.2	BVG	exon	421	684	.	+	.	ID=exon-BVG_T04.1-1;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1
BVG_C04.2	BVG	exon	1004	1259	.	+	.	ID=exon-BVG_T04.1-2;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1
BVG_C04.2	BVG	exon	1962	2169	.	+	.	ID=exon-BVG_T04.1-3;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1
BVG_C04.2	BVG	exon	2625	2889	.	+	.	ID=exon-BVG_T04.1-4;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1
BVG_C04.2	BVG	exon	3154	3735	.	+	.	ID=exon-BVG_T04.1-5;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1
BVG_C04.2	BVG	CDS	554	684	.	+	0	ID=cds-BVG_T04.1;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1;transl_table=1
BVG_C04.2	BVG	CDS	1004	1259	.	+	1	ID=cds-BVG_T04.1;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1;transl_table=1
BVG_C04.2	BVG	CDS	1962	2169	.	+	2	ID=cds-BVG_T04.1;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1;transl_table=1
BVG_C04.2	BVG	CDS	2625	2889	.	+	1	ID=cds-BVG_T04.1;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1;transl_table=1
BVG_C04.2	BVG	CDS	3154	3447	.	+	0	ID=cds-BVG_T04.1;Parent=rna-BVG_T04.1;transcript_id=BVG_T04.1;transl_table=1
BVG_C04.2	splign	cDNA_match	421	684	264	+	.	ID=aln-BVG_T04.1;Target=BVG_T04.1 1 264 +;pct_identity_gap=100
BVG_C04.2	splign	cDNA_match	1004	1259	257	+	.	ID=aln-BVG_T04.1;Target=BVG_T04.1 265 521 +;Gap=M170 I1 M86;pct_identity_gap=99.61
BVG_C04.2	splign	cDNA_match	1962	2169	208	+	.	ID=aln-BVG_T04.1;Target=BVG_T04.1 522 729 +;pct_identity_gap=100
BVG_C04.2	splign	cDNA_match	2625	2889	265	+	.	ID=aln-BVG_T04.1;Target=BVG_T04.1 730 994 +;pct_identity_gap=100
BVG_C04.2	splign	cDNA_match	3154	3735	582	+	.	ID=aln-BVG_T04.1;Target=BVG_T04.1 995 1576 +;pct_identity_gap=100
BVG_C05.2	BVG	gene	381	4041	.	-	.	ID=gene-BV-05;Name=BV-05;gene_biotype=protein_coding
BVG_C05.2	BVG	mRNA	381	4041	.	-	.	ID=rna-BVG_T05.3;Parent=gene-BV-05;transcript_id=BVG_T05.3
BVG_C05.2	BVG	exon	3863	4041	.	-	.	ID=exon-BVG_T05.3-1;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3
BVG_C05.2	BVG	exon	3289	3472	.	-	.	ID=exon-BVG_T05.3-2;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3
BVG_C05.2	BVG	exon	2831	3013	.	-	.	ID=exon-BVG_T05.3-3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3
BVG_C05.2	BVG	exon	1798	2019	.	-	.	ID=exon-BVG_T05.3-4;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3
BVG_C05.2	BVG	exon	1290	1475	.	-	.	ID=exon-BVG_T05.3-5;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3
BVG_C05.2	BVG	exon	381	783	.	-	.	ID=exon-BVG_T05.3-6;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3
BVG_C05.2	BVG	CDS	3863	3975	.	-	0	ID=cds-BVG_T05.3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3;transl_table=1
BVG_C05.2	BVG	CDS	3289	3472	.	-	1	ID=cds-BVG_T05.3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3;transl_table=1
BVG_C05.2	BVG	CDS	2831	3013	.	-	0	ID=cds-BVG_T05.3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3;transl_table=1
BVG_C05.2	BVG	CDS	1798	2019	.	-	0	ID=cds-BVG_T05.3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3;transl_table=1
BVG_C05.2	BVG	CDS	1290	1475	.	-	0	ID=cds-BVG_T05.3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3;transl_table=1
BVG_C05.2	BVG	CDS	652	783	.	-	0	ID=cds-BVG_T05.3;Parent=rna-BVG_T05.3;transcript_id=BVG_T05.3;transl_table=1
BVG_C05.2	splign	cDNA_match	3863	4041	179	-	.	ID=aln-BVG_T05.3;Target=BVG_T05.3 1 179 +;pct_identity_gap=100
BVG_C05.2	splign	cDNA_match	3289	3472	184	-	.	ID=aln-BVG_T05.3;Target=BVG_T05.3 180 363 +;pct_identity_gap=100
BVG_C05.2	splign	cDNA_match	2831	3013	183	-	.	ID=aln-BVG_T05.3;Target=BVG_T05.3 364 546 +;pct_identity_gap=100
BVG_C05.2	splign	cDNA_match	1798	2019	222	-	.	ID=aln-BVG_T05.3;Target=BVG_T05.3 547 768 +;pct_identity_gap=99.55
BVG_C05.2	splign	cDNA_match	1290	1475	186	-	.	ID=aln-BVG_T05.3;Target=BVG_T05.3 769 954 +;pct_identity_gap=100
BVG_C05.2	splign	cDNA_match	381	783	403	-	.	ID=aln-BVG_T05.3;Target=BVG_T05.3 955 1357 +;pct_identity_gap=100
BVG_C06.2	BVG	gene	421	3218	.	+	.	ID=gene-BV-06;Name=BV-06;gene_biotype=protein_coding
BVG_C06.2	BVG	mRNA	421	3218	.	+	.	ID=rna-BVG_T06.2;Parent=gene-BV-06;transcript_id=BVG_T06.2
BVG_C06.2	BVG	exon	421	737	.	+	.	ID=exon-BVG_T06.2-1;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2
BVG_C06.2	BVG	exon	1224	1438	.	+	.	ID=exon-BVG_T06.2-2;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2
BVG_C06.2	BVG	exon	2032	2378	.	+	.	ID=exon-BVG_T06.2-3;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2
BVG_C06.2	BVG	exon	2781	3218	.	+	.	ID=exon-BVG_T06.2-4;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2
BVG_C06.2	BVG	CDS	523	737	.	+	0	ID=cds-BVG_T06.2;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2;transl_table=1
BVG_C06.2	BVG	CDS	1224	1438	.	+	1	ID=cds-BVG_T06.2;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2;transl_table=1
BVG_C06.2	BVG	CDS	2032	2378	.	+	2	ID=cds-BVG_T06.2;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2;transl_table=1
BVG_C06.2	BVG	CDS	2781	2999	.	+	0	ID=cds-BVG_T06.2;Parent=rna-BVG_T06.2;transcript_id=BVG_T06.2;transl_table=1
BVG_C06.2	splign	cDNA_match	421	737	317	+	.	ID=aln-BVG_T06.2;Target=BVG_T06.2 1 317 +;pct_identity_gap=100
BVG_C06.2	splign	cDNA_match	1224	1438	215	+	.	ID=aln-BVG_T06.2;Target=BVG_T06.2 318 532 +;pct_identity_gap=100
BVG_C06.2	splign	cDNA_match	2032	2378	347	+	.	ID=aln-BVG_T06.2;Target=BVG_T06.2 533 879 +;pct_identity_gap=100
BVG_C06.2	splign	cDNA_match	2781	3218	438	+	.	ID=aln-BVG_T06.2;Target=BVG_T06.2 880 1317 +;pct_identity_gap=100
BVG_MT.1	BVG	region	1	16731	.	+	.	ID=BVG_MT.1:1..16731;Is_circular=true;Name=MT;genome=mitochondrion;mol_type=genomic DNA
BVG_MT.1	BVG	gene	5272	6315	.	+	.	ID=gene-BV-07;Name=BV-07;gene_biotype=protein_coding
BVG_MT.1	BVG	CDS	5272	6315	.	+	0	ID=cds-BV-07;Parent=gene-BV-07;transl_table=2
BVG_MT.1	BVG	gene	6316	6384	.	+	.	ID=gene-BV-07t;Name=trn;gene_biotype=tRNA
BVG_MT.1	BVG	tRNA	6316	6384	.	+	.	ID=rna-BV-07t;Parent=gene-BV-07t
BVG_C08.1	BVG	gene	381	3661	.	-	.	ID=gene-BV-08;Name=BV-08;gene_biotype=protein_coding
BVG_C08.1	BVG	mRNA	381	3661	.	-	.	ID=rna-BVG_T08.2;Parent=gene-BV-08;transcript_id=BVG_T08.2
BVG_C08.1	BVG	exon	3404	3661	.	-	.	ID=exon-BVG_T08.2-1;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2
BVG_C08.1	BVG	exon	2948	3126	.	-	.	ID=exon-BVG_T08.2-2;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2
BVG_C08.1	BVG	exon	2349	2527	.	-	.	ID=exon-BVG_T08.2-3;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2
BVG_C08.1	BVG	exon	1596	1812	.	-	.	ID=exon-BVG_T08.2-4;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2
BVG_C08.1	BVG	exon	381	897	.	-	.	ID=exon-BVG_T08.2-5;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2
BVG_C08.1	BVG	CDS	3404	3573	.	-	0	ID=cds-BVG_T08.2;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2;transl_table=1
BVG_C08.1	BVG	CDS	2948	3126	.	-	1	ID=cds-BVG_T08.2;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2;transl_table=1
BVG_C08.1	BVG	CDS	2349	2527	.	-	2	ID=cds-BVG_T08.2;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2;transl_table=1
BVG_C08.1	BVG	CDS	1596	1812	.	-	0	ID=cds-BVG_T08.2;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2;transl_table=1
BVG_C08.1	BVG	CDS	725	897	.	-	2	ID=cds-BVG_T08.2;Parent=rna-BVG_T08.2;transcript_id=BVG_T08.2;transl_table=1
BVG_C08.1	splign	cDNA_match	3404	3661	258	-	.	ID=aln-BVG_T08.2;Target=BVG_T08.2 1 258 +;pct_identity_gap=100
BVG_C08.1	splign	cDNA_match	2948	3126	179	-	.	ID=aln-BVG_T08.2;Target=BVG_T08.2 259 437 +;pct_identity_gap=100
BVG_C08.1	splign	cDNA_match	2349	2527	179	-	.	ID=aln-BVG_T08.2;Target=BVG_T08.2 438 616 +;pct_identity_gap=100
BVG_C08.1	splign	cDNA_match	1596	1812	217	-	.	ID=aln-BVG_T08.2;Target=BVG_T08.2 617 833 +;pct_identity_gap=100
BVG_C08.1	splign	cDNA_match	381	897	517	-	.	ID=aln-BVG_T08.2;Target=BVG_T08.2 834 1350 +;pct_identity_gap=100
###
```

## panel\_contigs.fa

[Open the file](inputs/panel_contigs.fa) · FA file, 46 KB

```
>BVG_C01.2 Canis lupus familiaris targeted reference contig, locus BV-01, 4299 bp
GTCTAATTTCAAAAACGTCTCTATATAGACAATCTCCTACAACGTTACACTTGGATATGTATTTCCGAAC
ACAGCCCCAGAACCTCATTGGCGAGGCGGGAAATACTGGGAGTCTGGATTGTAGATGTAGGTTAAGAGCC
ATTGACTAGTTAACATTCAAGGTTTCGGGACATTGAATTGTTGCATAACTCGCATAATATCCAGTGGGCA
AACTAATCCCAATGGCTTAAACGATAAAGTACATAAGCTACAACACTAAGGATCAGTTCGATTCGCTCAC
TTGAATTTACCAGAAGTTTGGCTTATTTAGACATAAACCGGTGTGCTAATGGTTGCATTTAGTTAATCGC
AAGATTATCGAACCATTAATATTTAATCACTCCCTCGCAGGAAATTTACTTGCATTTGACTTGTGTTCCA
TTGGTATCGGCCTCGCCTCTCAATGTCGCCTAGAGTGTGAACCGTCCACCGAAATTATTGCCTCCGGACC
GGCTTTCAGCTAATGGCACTGGGTCGAGTAAGCTATGGAGCTCAGGTGGTTGCCGAGGCATGGTAACAAA
GACCAACAATGGAGATTGACGAGCTGTGGTTGACACTCTAGAATAGGTTCAAATTTTGTAAGGCAGTTCG
AGCTATTTATGTCTGATAGTCCTAGCGTATGAACATGCCATCCGTTCTACTGCTAAAAGAAGATGGGAAA
TTCAAAAGAGATGTAACATGCGAAGAAGATTGTCGGCATTCCGGGTCCTTAAAGTGCGAAGACCAGCTCA
TAAGCGCGGGTGACTCTGCTAGCCCCTCACTATTTCGTAATCCAACCTCTTTCGTTTTACGACAGATATA
CATCATATCTTTGTTACTACAAATTGACACACCAGCTTACGGCGACGCATTAGGTCCACTATAAACCATT
TTTTCTTTCCTTCCCTCAGCATCGCGCGATGTGCGCCACCATGTTCGCCGGACCGTACTTGATATCCTCA
ATTCGCCCAGCCAGAGTGCCCGTGAAGGCGAGGTCGCTGCGTTGGTACATGGAGTTTAAAGTTCCCACAC
GGACTGTTAACGACAACATGAAGGCCCAGAAGTACGCGCAGATCTGGTACCGCGAGGCCGAGTTGCCGGT
CGCGCGCCGTACAGAAGCTTTAGACCGCTGGACACCCAGGGACGAGAGCTGTGACGCCGCGAGATTCAAG
GTAAGAGATTTTAGGAGAGTAGCTATCGCGAAAGTTAGTCTGTGCATTCCTCCCAATGTGTGAGACCCTC
CCGTCTATTGGTGGCCCTCATCTAATGGCTGTTAATTATCCTGCAAAGGATTAACGAAGGAGTGAGATAC
CCTTTCATGGTTTAGCTTAACGAACAGTACCACAGATAATCAGAGAAAAAGGGTACGTAATCCGATTTTT
ATAAACTATTTCCTAGTCCTTGCAAGGACCATGCACAAATGCTGGTATGTGTTGCAGAGATCCTGTGATA
GAATTATCTAACAAAAACGCAAGACCCAGAGGCGTTAGGTAGCGCAATCTTTAAACTCGACAAGTAAAGA
ACGGCTTGGTGCTCAACTCTCAACATAAGTCAACTATGTTAATGTGGTTACTATTTTCCATTCCCTCAAT
ATTATGAATTTGTGTAATGTTAATTAATTCTTGACTGTTAACAATGGTAGGGCAACAGCTTCGGAACTAG
TTAGGTTTACTATCTCTGCGATAAAGTTTCTGATTTACCGTGGAGACTGTATGCAACACAAGGATTAGAA
CTGTTAAGACCTAAATTATATGAGCACTGTTGAGCCGTATTTCCTATGTTACTTTTATTTCGATCCCCCT
TGGTTACGCCTCTTTCTTCCCTCAGATTGCCCTTTCGGTCGCTTTAGACACGCACCTCTCGTGTCACACA
CATTGGAGCAAGAACCGCAATGTGCTGTTCTACGAGCGCCTTCACGTAGGAAGCGCGACGTTTAAATGCG
TTTATCGGGCGTGGAGGCACCTATTCGGCTTCAAGTTTGACTATGAGAACGACGCAATGAGCAATGTACC
TGAACATAACCACTATAAGCGACACAATGCCAGAGACAGACAGTGGTACAATTACTCGGAGAGATGGGAG
GTGCGTCCAGTCCAGAGACATGGCAAGGTAAGTGGCCCTGTAAGATACAGAATCTTGTACATTACGAATG
TTCCAGCGTCCGTCTTGTTATGATTATGCAACGGTTTCCCAGGACTGTTCATTTGACCACATACAGGATA
TTCAGCCGCTCACAGTGGTGAGGAGTCGAGTTAACTTCTTACCAGTGGCTTAATAAGGCGATGTAGCAAT
CTAATGTTCAGTCTACACCCTTATCCAGGCGAATGCCAGCTCCTGTGTTCGGTAATGCTGAACAACAACC
TTGCACCCCTTTACAGGGCTCTTTTCTCTTTTCAGCAGGACGAGACGGGTAGGCGGCAGCCCGAGGCTCA
TGCGCGAGCACACCCAGGCGACCTGCACGAAAGGGAGGGCACGGACAATGACCATGAGAAGTTAGACGCC
TTCTACGAGCATAGCGTATTCGTGAAGCACGGCTCCCTGATAATTGCTTGCTTCGCAAAGAACGATAGTG
TAATCATGTCCGTACCGGAGTATCCGTGGGAAGTTGCCCATTTGGCGTTGGTTGGCAGCGAGCTACTGAG
CGGCAGTAACGAGATGCAACTTGTGGTCATGCCATGCTCCCTCGTAAGTAGATTGGCCATATTGCAGACC
TATATTTTTAGGACCATCGCGAACGGAGTGAGAATGCTGACACGCGACCAAGGCCGCAAAAGAATCAACC
TTACCGCTGAGTTCGGAGTGCAAGTTATGCAATCAGTATTTATATCCGACGGTTATCTTAATGACCCAGG
GAAGATTAGCCACAACTGATGGAGAGATACCTAACGCTAGAAGACTATGACAAGTTTCGACGGAAATGCA
GGGGCCCAAAGCGTGGCTTGTCCAAGTCTTTCTGTACAAAACAATGCTTAGTGGTCCTCCACAATGCAAT
TAAAGGCAACCTTATAAATATTCAATACAAAGTTTAATATTAATTGACTAAGTTTCGTCCTGATTTTTGT
TTTCGGGTTCCCTAGAGCAAAGCTTGGGATACGACACTACGGTGGACTATAGATTCGATTAGAATCCTCA
GTAATTTTCCCCCATCTTGCAAACGTCTCCACGTGCTTTATAAAACTACACATATATAAAGCCCATGGTG
TCTTGTTAAAGATAGAATAGAATGTTTGTTCCGGTCATTTAAAATTATCGTGATCGTAACCGAGCCCCTA
GAAGTTTTAATTGAATGCACCTCTAACGGCCCTAACATCCCTTGACACTTAGGTTTGAACCAATTTGGCT
CCACGTAACTAAGACCAGCTTTTAGGAACTCAGGCCAATAACTTTCCTCATTATATATTTCTCTTTCTTC
TCAGATGGCTCATAAACATCGAGACGGTGGACCTGTTTCGGAGATGGAATACGGTATCGCGTATGATTTG
CAAGACTTGAATACCAAGGCGTTTATTCCAAAGGTCTTCTATTACAAAGAGGCGCTTAACTGTTATTGGG
AGAAAGGCGGAAGCGAGCCTTTCACCTTGTCGATGAGCTGCGCTTTGAAGGAGCTGGGCCGTGTGGCCAC
GGTGATGCTGTTCCAGGATTTGGTTGTCTTCTCTCTTGTGTGAAGTATTAGGATTTGAGGGATAAAGAAC
CCTCACCTCCCCGATTGTCTTAGTATGACCATTATGTTTGTCAGACCATACGCGCCCAGGTAATCTTCAA
GAAGCAAATACCTGCATACAGTTTATGTCGAAAGTTAGGAAGTGGCTTTCAAAGTCAACATAGGCATTCA
TTACTTAAGTGATAGGAGTCAGGAACTGTCCCGTGGATAGATGAATAAAAGCGACCGTTCAACTCACACG
CTCCTATACAACAGGTGGCAATTCCCACTTAAAAATTGCACGTCGTGCCAGGACGAACGGAAAGATAAAA
TATTGATTCACGATCAGATATTAGTTATAAGCTGCATCTATTCCTTGAGTGCTGAAATAACCAAGCGGCC
GAAATCTTTACTACCGGTTGGCCTTTCTTGAGCAGTTTTGGAATAAGGTTTTGTATCAGCCCTCAGCCTA
AATATGTTATGATCTATAGAGCGTAGACAAATAGGTGGCGGTCGCATGTAATATAAATTCACATTTATTT
ATTCGCGGGCGACTTGACGCATAGCGGTGGTTATAGATAGGAAAATAAACCCCCTATTGTTGTATTGTTC
TCCTTTGTGCTAAGAATACCGGGCGTATT
>BVG_C02.2 Canis lupus familiaris targeted reference contig, locus BV-02, 4924 bp
TCATTTTTGATGAATCGTGGGAGCATTGGGTACAGTGAGATCTATTGTCAATGGACCGGGTTAATAAGTT
TAGTCGACAAAAGGGTCCCTCCATTTACGCTCAACCTTCAATAACCTATTCTCGACATATTACCCATGGA
TGCTAAGGGGGCACTGCTAGGGTCATTCTTTAGACTCGAAAAAGAGTTGACTTATTTCATAAATGCCAAA
TTAACACCTTGGTGTGTGGAAAACATAGACAAACGATAGGTTCAATTACCACTTGACAACGCTACAGAAT
CGGTACTTCGTTTACAGTAGAAAACGCACCAAGTTGTGATCTTAATTACTAGTTGTCTTGTCTTTCGAAG
ACCCTCATCTGTACCGTGTTATTATGAAAATGGCTTAACTACAAGACAGATTTATTATTACCTTAACCAT
TTCGTCTAGGTCGACGCTGCGTTATGAATTTCAGTTATGTTGTGCACTGTAAGCAAATAATAAGTGCCAG
CCGTAGTTTGGGAGCTCACGAATAAGAATTAGCGCGCTGTAGTGGGTCAGATAGTAGCCTGTAACTGGAT
CTCATCTTTTTAATTACTTACAATGGAGTGGATTCCGTCGGGACAACTGATCCTCCTCTGTAGGTGAATT
AAGCACTTTGCACGAAATCAACAAAAACAATTGTAATACGTATTCTATTATGTAATGCCGTCACGGGTCG
TTGGCAGTTACTGTATCAGGCTCGTTAATATCGGGTTCGAACCACGGTGTGTCATCCTTAGTGTACTTCG
TGACCTCGTCACCATTGATATGGCATGCCGTGACACTGATGCAGAACCAGATACGAAGGATTGACGGGAT
GGAGATGCTGCGGTTGAATCCGTAGCCTTTGGGTTTGGATGTAAATAGCTCGGTGCTTAGCATCAGCTGA
AGGAAAAGAAAGGTTCTGTATTGACCTGGCCGCATTGACATGACGTTAGTTTAAGACGAAATTATCCCAA
TCACCCTGCTATGTTGCCTCGCATTACGATTTGGTTAGAGGTATTACATTTTGTTAAAATGAAGCCGGCT
AGAGACGATACACAAAACCATATAGCAAGCCGCGCTGATGCAAGACAACTGCTGTACAGGCAGAATAACC
TACGCGTTGCAGCTAAACTACTACCACAGATTGCTGTCTGTATGAGGATTGTTTTGAACATTTGCCGGAC
GGATAATCCCAACTTAGTAGATAGCTTGCATCATTGGTATACATTTCTGAGAGAGTCGGAGACAATAAAT
CAAGCGCAAAAGGTTTCGGGGGTCGGTTGCCAGCAGACGCGATGCCATGCACCACTGCAGTGTTACACCT
AGGTTAGCATCAGAATTGTACTCACTGATCCCGATCTCAAGAGCAATAAGACTAGATGCACCAGCTCCTT
CGGCAGGTAGACGCTCTCGTCCTTGCTGTGTCCAATTTCGTGGTTCCCGGTTAGGGCTAGCTTGCCTGAC
AACTTGTTCCCGTTAACCTTGTGGTTGAGTTCGTTGCCCGACCGCGGTTTCCTCGCCTTTCTTTCGCCCT
TCTCCCAGATAGCGGTACCTGAAGAGGAAGAAGAACCTCCCGATGACGAGGAGGAGATGAATATGAGCGT
CGGTTCCCTCCATATAGGAATTAATTGGTGGGCCCGTAACGAGTGCAAATGCAGACCCCGAACTAACTTG
TTTAAGTAGAACGTTTCGTGATCAGTTGCAAGGCAGGACCTTGAGTGTCTGGCTTCAATTTCAAGGCTTA
ACCGACACTTAAATTGTTCGACAGCCTACCGGCTAAAAGATGTTCTGGACTTACGCCTGAATCATAATAC
TTACCGTTCTTGAAGGTAGTGGACTCCTGGGTACAAACGACCGGCTGACCAGCGCCCACTTCGCATATGT
AGGTGTTCTCCCGCGTGGCAACTCTCTGCCCGACCTCGTCTGAAGAGGAGCCATGGATGACAAAGCAACT
TGTTTGGCGCAGCGAGCCTTGAAGGATTATGTTTATTAGAAGCGCTAACGGCTCAGAACAGCCTGAAGGG
GGGAGGAAGAGAATATCACCATTATAGCCCCGGGATGTTACTCACGTTCGCACCCTGCTTGATTTATTCT
GCAAACTGATAAAAGGTTAAATGTCGAAAACGTTTCCGGGGACGGCTATTATATTGGCAATTGCTACCGT
ATGATGGAATATCCTGGCCTAGATGGAACATCATATTTGCGAAGCCACCTAGAGATTCTTGCAAAACAGC
GGAGTCCTCAAGGCATGCTTCCATACGTGTGGATAACATACGCATGATCATATACATTAGAAATAGTGGA
TCATATTAATTCCGGAATTTTAATTTAACAGTATTGATTGAAACCTTTTCTCCTCCGAGACGGAACTCAG
AACACTCGCAAGTAACTCATGAGTAAGATCAACCGTCGTCCGTAACATGAAATACTGAGGTTTTGTCGAG
TATAAGTTAGAGTTGGTCGAGTTTCCTGGGGTTGGGATTAGTTCCAGCTGGTCTCTAGGTCACATTCGTT
AAAATAGGTAGACTTACACTCAGAGGGTTGTTTCGTAATAGTACTTGATCAAGTCATCCTCGCTTAGGGG
ATGATGGTAATATCATAATCTATTTGTATGTTCAGGAACACTTCTCTTACCCTTCGATCCGTTGCCCAAA
GTCGCTAAAGCAATCTTGGGTCCCTCTCGGACTTTGGTAGTGGCGAACTGGACGCCTTTCCGGTCTGGGC
TGGGACACAACAGCGTGTCAAGTTCACAAGGCCACACAAGGTTCCACGAGGGCTTTATAATGGAAAGCGG
CACCGAGGTGCCTCCTCTGACCAGACTGAGGGGGAGAAAAAGACACAGTTTCCTTATAAACCGAAGTTGA
ACTTATAGTTTAGGTTTTAAAATCTGTACTTGCCCTAACAAACCGATGGATACCTGAAATAACGGAAAAT
CCCCCGCCATAAAGGAGGAAGTACCGGGCTGCCGAACCCATACACTATGTGTTACCGCGTCTAACTCCGA
GCTACAACATCGGGATTACATACGAGATTCGACGACTCACTCGGACAAATGTAAGCTCCTGTTAATCTCC
AGTCCACGTATCGTGGTAGTGACATAGTTTCCTTGTTCAATATGTATTTGTTTAACACCGAATTTCTAAC
GATTACACAATAGTCTTTCTCACCACCAGGGAGAATCGAAGGGGATTCTTACATTTCTCGCAAAGCCTGA
GTGGGAACCATCTTGGTCTGTTCGGATTCTTCTTCTTCCAGCACATAACCTATTGAAAGGATAACAAAGT
TGCCGTTTATGCAAGATACCGATATCTGCAAGAGCTGCTTCTCGATCGCATTCCCTGTCAGGATGCGACA
CGGCTCCGCGTCACATCTGGAAGAAGAAGAGGGTTAAATGCTTGTATAACCCATGGATTCATACATAATG
TTATGCCTCCGACGCAGTAATTTGCGGACTCAGTTAAGGGCAAACTTGATGGCCGCATGGTTTCCCTCAT
AAATAATAGCGGCTAGCAGAACTAGTGATAAAAAGGAAAGCACAGTAGAAATCAAAGGGAAGCACGGAAC
GCTGTGACCCAGGGATATTGCACAATACCAATCGTTTAGTACTAAAGGGTCCTGCATTCACGCTTACTGA
AAAGCCCGTCTGCCACAAAAAGTGGCTGGCCCACAGGTAATATCTACAGTGTTCGCTCGTTGTTGCAGGG
TCAGTTTTTCAAGCCATAATTGTGCTCCAAGGTAGATATGAAGACCCTGAACATATCACCAAGTTTAATC
AAGTGCTGGTTGTTATCTAACATACCTGTACTCTGACGCGTTAGGGTAGCATGGTTATGACTACAAGTAA
TTCCGTGCAGCTGAGACCTAGTCTTCAGGACTTGCATGCAGACGTGGTGGAGATCCTTTCGCTCACCCGT
AGGCTGGTTGATCCACAAGTGGCTTATGGTCCACGTGCAGGCCATTCGTATCCGCATCTTCGCGCAGCGA
GTAGTTTTTGTCATACCACCGCTCATTAGCGCTGTTGTGCCCTGCGTGGGTGCCCACTTTCATTCGTGAC
CCGGCGTCGATCTCGGATAAGAGCCAGGTTAGGTAGTGTGCCTGAGAAAGAAGAAGAGGAGTGTAAACGC
ACTAACCATTATTGACCTTATTCAACGCACAGCTAATCTTCCGCGTCTTAATCGTAAACAGAACTTCACT
GGGATGGCCCACGCACCTTAGATGCGGCTATTATTACGCATCTATATATCAGACATAAGTTCTTAACAAA
GTGATATCAATTATAGCCCAATAGGTCCTTTGCTCAGGGGGTTACCGGCCCCGTGCCCACTTACGGCCAC
GATAGAGCAGGCTGACACTGCCGCGCCGTAATCGGCCTTTCTATCGTGCTTAAACTCCGTCCTGTAAATT
TCGTCTTGCTCACAACGCATGGTGGCTTTTGTAGCCCCCTCGGCGTCCCCCGCGAAACAACGCACATAGG
GCTCGGGCTCGGTGTACGGTTTTTTAGTTAATAACTTAAGCAGCGATCATGTCTGGATAATATCCCGTGC
CAGTTTTTGAATCAGGTTCCCGATCGGTTTGATATCATGCCGGAGAGACTGATTGAAAAGCTTCGGCGCG
ATCGTACGTGAATCGTATTTGTAGTATGAATTTTCTACGACAGAGATATATTTACTAGATTCTCCTGGAT
CATGGGTGGTGAACACGGTATACCAAACTCGGTGCATATAACGTATCGCTAGTGCTATTAATTCTAAATG
TATTTGTTTCATCATTAATCCGCCGTCCTTTCGGCCCCGATATTCTTATTAGATTGCCAAGTACGACGTT
TTATGGTCAAAGATCACGCACAATCTTAGGCATAAGACGTTATCAGAGTAATTAGCCTAGCTTATTATAT
ACTCCGATAGCGATGAGTTTGTGA
>BVG_C03.3 Canis lupus familiaris targeted reference contig, locus BV-03, 3908 bp
TAACATGGAACAGTTATAATCGATAAGGTAGTTAAAAATCCTATCCCCGATTTCAGTATCATATTAATAC
TGTATAATATCTATCCTAGACGGGATGATGAGTGGTAAGATGAGTGGTCAATCTCGGAATCCGTTACTAA
AAAGTAATCGTCCTCATAGTTAAAAGGTTAGTGCAGTTGCCTATCGCTCTGCAGAAGCTTTTGGAAGGTA
TGTTTTATTGTTAATAGCGAGGATAGCCATTTATAGGGCGGTCAAGTCTAACTTCGCGCGCTAGACGAAA
TAAGCGTTCATTCGAGGTTTTTACCCGATAATTTGTGGGTAATACTGCGCGTAATTATCCGACTAAGGGC
TATGTAATCGTGTATTCGTTTATTGCGTAGCCTAAACAAAATCCGATTCTTTTATTATTCTATCTCTGCC
ATTTTTCAGCGGTGAGAAATCGGAGTGTTCAGCTAAAGAAAGTGTCTCCCGCAGAAATGGACACTAGTTT
TCCGAACATACGAGAATGGGACCTTGAAATTTACAATAATATCAAATCGGTGATTATTTCTCCAGCAGTT
TAATACATGAAGGATAGGTCCTCTGTAAAAGTCCGAAAAGTCAAACCGGGAGTCGCTTGACGCGTCAGCT
CTTCACATATAGTTTTCTTTATTAGGAGGTGATCTTGCGGAAGGAACGCATAAGCGTCGGCAGTCCAGTA
AATGTAGTTACTACGGATAAAAGCCAAAATTCGCTAGTGAGGAGAGATACATCTTCTCGATCTAACATTT
AGAAATTATTCATCACACGCCATTGACCTCGAGGCTTAGTATCAGGACGATGACGGACTCCTTTGTAGCG
GCCGCGTAGCCAACCGGCTCTGTGTGAGCCAGTAAATCACCCACAAGCCCGATGAAGAGGACCTGCTCTT
CTAACTCGCAGTAGGTAGGCTGACCCTTGAAGCGCGTGTAAGGTACTAATTCGTCCTTGCGAAAGGCGGG
ACATCGGCACTTCGGCTCCCATTCCGCCAACGCGGTGTTCGGCCTCACATTCGGCAAGACAACCTTGTGT
TGCATCTCTCGAACCGTGGCTTGCTGGAAAAAGAAAAAGGTGAGCGTGCATAGAATGGCGTAACTTGTAG
TGTTAGACGGCTGCTTTAAATCTGTACAGAAAAGGCCCAGGAGGGCCCAAGTGATTTATGTATACCTAAC
GTATGGTGCAAAATGTCCATGATAACACGCATAAGTACACCCAGTCGCGCAGGGCTTGACGTGCTTTGCA
GTATAATCATCAACCTAACGCGGAGATAGTGACGGTCTTCTATCTCCTAGAGTATAGTATCTTTCCAATT
GTGTTTGAAAATAGCTGCGACTAGCATGAGGACCCAAACAATCGTAACACCATGATGAAAAGAGTATTAA
ACCATAGTAGAGTGTGTAGCTTCGAGGGACGCCTCTCAGTGATATTCTGTTTGCCGGGGGTGCATGCGAT
TAACGATGGTGGGTCACTAAGCCCTGAAAAGGTACGGCCAGCCGCCTGTTGACCATAACGTGTATATCAG
GTATCGATTGGACGTTTAGTATTGACCTCTAATCATCTTTCTTACATCATTACGCATGGCTGCAACGAGC
TCGTGCGCGAGTATCTCCTGCTGCAGACGGCGGTACTCCCAGACGTTCTTAACAAGGACGGTCATGTACG
CACGGGCTAAGTTCGACTGCTTGGGAAATGCTTCATTGTCCTGGAGGCCGTATTCCGCCCGCGGCTCTGA
GGGCTGTTCGGTGACACGAATGAACCGATCGTTCTTTGAATTCGTAGAGTCCCGCAGATTGGGCGGTGCA
TCCTGAGAAAGGAGGAGAAGACAATTGGAAAATCTCACAAAGCCGAATGCCTAAAAACAATGGGAACACC
CTGGTTGAATACAGAGACCTTTGCCCGTAGCCAAAATCATATCTGGTCTGAATAATTATGACAAAGGTAC
GACATATATTTCAGGTCCTTCTAGAATGGATAACCATTGAAGAAGGCTGTCCACTAGTTGTACAATAGCC
TTCCTAATAGTAATTGGACGGCACCAAAGACGATCATCAGGGGTGGATACGGAAGTAAAAGGCTAGAATA
AGTACTCGCGGTTCTCAAGCGTGCCGAACGAGTGCTAGAACTATCCTAAATACCTCAGCTCACGTATTCG
GTGCGAAGATGCTTGCTGAGACCTAACTGGGCGATTTCTCTCTTCTGTTGGCGCCACGCAGGGAAGTTGA
TCTCGGAGTCGGACGCGATGAACTCTAACCCAACAGACTTGTCGATATTCTGAAACCCAAACCGCCCTAC
CATTTGCCCGTCTTGCTGGCCCTCAAAGCGCCGAGCTGGTGCTTCGGCATAGATGCCTGAAGATCCGGAT
CCCGCCTGAAGAAAGGGGAGGAATACGGGAAGAAAGCTATAGGGCAAATTCGTAACGGGACTTGAGTCCC
ATACAGCGTCGGAAACTACGGACCCGCAAATTTCCTTTGACCCATATTTCCAAATCCTGTGTCTTGCATG
CTAGCCTGTATCATGAGGGACTCGAGCAACCCACTAGTATTCGAATCCGCAAAAAGGACTTGGTAACAAC
AGGACTTGGAGCGGCCAAGAAGTCATAAAGTACAACTAGATAGAATTTCAATAGAAAGGGTATCAGGGTA
ATCGGCTCCAACAGTATCGCACACGTAATTTTCTTATGTCGGAACTAAGATGTATAAGGAACTTATCCAA
TATAGACATGCCTGCACATGTGTATAATAATCGTTGACTAATGACAATGACCAACGCATGTATCGCTTTG
ATATAAAAACATCTATTACCTATTGATATTGACTATCCCCACTACCGTAAACTTTACTACATCTATGGCA
CCTATCCCCAACCTGGGTTTTTGTATATGAAAATTATAGTACTGAAACGAAGAACTTTGTAATCTAATCT
CCTCCGAATATACACTTGAATTAAGGCATCTGTCGTAGAGTGGCTGACTTGATAGCCTCCTACATCCTAG
TGGTCAACATACTTGAACAACTAATTGGCTCCGCCACGGCATAGATTACTATCCCTGCGCGGGTGCACCA
CATACAGTTATATTCTCCGATTCGGAATAACAATGGGAACCTTAGTTATCATGATGCTTGAATATAGCAG
GGGACAATAACATATTTATCAATTAGTTGTTTCCTTTCACTTTAACGCGATGCATGTATTCCCTCTGATT
GTTGAGTTAACTCGACGGCGTTGAAATTCTTACTATGGCAACCCACGTCAAGAACAACGTTTCAAAGAAG
TTCTTGGCCAGCTGCTTCCCATCCTGCGGCAATCTTAGGCAGACATGCGTAGCGGACTTTATCATTTCCT
CCATGAGCATGAATCTGAAGAGGCGGACAATCTCCATGGTGGCGACGACCAGAGCCTCCTCACCTAGCTC
TGCCACCGCGCCTCCCCAGTGATGCGTCATTGTTGCGGTCCGGGGGTGGAAGAACGGCCCTGTAGTAACG
GTCTAAACCCGTTTTGATCATGGCAGAAGACCTAACTTGGTCACTAATTCAAGTTAACGTTCAGTACAGG
ACCTGATATCGGAGCAAGACGAAAAGCTGGTTAATATCTTTGTCCAGGACGCGAGCCTGACAAGACAAGC
TAGCTACTTTTTAGATGTTCTACGGATGATCAGACTACATTAGCCTTTTTGTATCCACCAGTCACTGATA
CCACTTTACAGAACGACATCAGATCACGTGTAGCCGCATGGATGTATACTGAAGTTATACAATGCGCTTT
TCAGGTCAGCAAGTTTTTCACTCGAGTTAACATTATGGAACTCAAGTGAGTCAATTCATCATAGAAGCCC
TGACTATCCAAACAATCGCTCGGTGCTAAGTGTGCTGTTACATTTGTGGAAAACTGAC
>BVG_C04.2 Canis lupus familiaris targeted reference contig, locus BV-04, 4115 bp
ACTGGTAGTGCGACCAGGAAAATAAACGAAGACTCTGAGTGTAAAGGACGAAGCAGCTGGGCCGGCTAAC
CGTATTGCCATTCAGGTAGTATATAACAAGTTACCCACCTTAAAAGTATAGACTGACTAATGTCGCCTGA
CCTACCAGCTGCACCAGTCGCCCTTTTTCAGCGACCCTCCCGATCAGTGAAACCCGAAGACGATAGCTAA
AGTACGGTTGACTCAATATAGCCACACGCCTAGAGTCTGTCATTCGTATCTTTGCGCATGTGAAAACCGA
GAATTTGCATAGGGCAACGCCGTCTATTACGATACTAGATAGGTTCTATCGTGTCCTATCGTTCAAAATA
AGTATGGACCGTCGAATGACATTCGGCAAGCCGATAACTACAGTATAACTCGTGTGTGGATTCAACTATA
GCCCCTCCCCCTACTGTCGATGTTCTACTCGGCGGTCTCATCCTTTTCATGACCCGGCCTTCCGCTCAGC
GAGGTTTAGTCTGGGCAGCTCATTGGCAACCCGTCGGCAGACCGGCGTAACATCGGCGCCACCATGGACA
AACTAGTGAAGGTCTATGTCCGCGCTTCACAAGCAGAGGCAGACGTTCTCGAGGCTGAATCGTTGGGCAT
CGACCACAAGAGCCTCTCTGTTTACCACTATATCTACGTCTTAATAGATCTCGCGTGAGCGGGTGTCGTG
TTCGGAACTCGAAAAAGCGAGTTAAGAGGAGGTGACGAAGCTTAGTCAATTTTCTTCGTTCCTGCTTGAA
TAATCTCTTACACTTCTAGAAAAGGGTTTGAGACACGCTAGAACACTTTTACATATACTTAGCAGATACT
CACTGCGTGGGTAACATTCCTTCCGACGAACTATCGAACTGTATTTAATTTTTCTCAACGTATATAATAA
GAACGAAAGGATTCTGCCCAGTGCGAAGGTAGATGCAGTGCATGCTTGTGGGAGGACCGTTCTCCTTGTT
TGTCCGCTTCCTTTCTCTTTCAGGGTCTGGCAACCGCGTGCTTACTATTGCGCGTACTCCGTGATACTCC
AGTACATCTACGGATGCGAGCACCAAACGGTCCTCCCGCAGGTGGCAATCAGGAAGGTGCCTAGGCTCAT
GGTGCCCACGCCGTGGGACGTTCTTTGTGGCGTGAATCTCTCTTCGACGGAGCCCCCCTGGAGGAGCACG
AGCAGGTCGCCCTGAAGTTAGTACCCATTCAGACCGTCCACACCCGAGACAAGTACACTGTGACGTGCCG
TAAGAAATCTGTGATATGGTCGTACAGCTGCACCTGGTCAAGATTGCCCTAAAACCCAGATCATTGTCCA
AGCCTAAGCATCATTCCATATGTAGTAGTATAAAAAGTATTCCCGAGGATAGCCGGAGACTTGTCCGCGG
CGTCTAGACGCGTGTGCGTTCCACGACCGATTTAAGTACAACTCTATCATAGTAGTGCACACATATGTGA
TAAGATGCTATAGTTGGTCATTCCTGACTCGTAGTGGTCTTGGCTCATGATGCAATAGACCGGTAGACTC
TTGTAATAGTATGCCCTTAGGGGATTTAATCGTAATCTGTTGATAATAAAAAGGAGAGACACTTTAGGAG
CGCCCGCCAGCTTCAAATTCCATCATTTAACAACGAATGGATAGCGGAGATCTGCCATTTTTGGCAATAA
ATCACATAACGAATAGCTCTGGTATTACTGCTAATTTTTGGGATTCCCCGTCTTCCCCGTCTTATTCCCG
CTCACTTGGAGTGGATACTATATACACCGATATGTTGGTTTGCTACTACAGGTCACCGTTCATCAACCCT
TATCTAATTATAATGGAGCTCTTGAATATTTCAACCGTGTGTGCCCTCAGTGTTCTTGATTACTAACCGG
CATAATATCTGTTCCACAGCCTGTTCGACTAACGTATATAAGCTGACCGACTCGTCTCTCTCTCCTTTCA
GAACATGTGGAGTGGCTCCTATTCGAACAGGAGGGACCGAGGCCACTCCGGGCGGGTGACATCGACGGCA
CTAACTACTGCTTTCGCACGGAACCCGTAGATGGGAGGAAGGAGCACTTTAAAGCGAACACGGTGGCATC
TGTGATCTCCTCGAACTCGCTATTATGCTGTCCCGCGTACAAACCACTCGCTCGAACTCAGGTCGGAGAG
TAAGTTAACAAGTCGCCTTTGTCAATAGAAACGTAGAGCGGACTTACGAACATTAGATTAGATCAAATAT
AATCTAACTTCAACAAGGACCCGATCGCCGAACCAAATGCAGTGGAACTCTCGAACGCATTCATATATTT
AATTAGTTAACGTGTCTATCACGAACATAAATAAGAGTAAACAGATCCATAGTGCTTCACATAATCTTGA
TAATGTATAGAGTGTACGATGGCGAAGCGACAGAAGGTACCCGCAAATTAGTATTGGGCATTTAAGAAGC
TCCTGTTTTTGTTGTTGCGAGCATAGATGCCCGTCTGAAAAATCTACTATAACAGTACTCCTGTCGTTTA
AAATATATGAGAGGGGAATATATTTTCCAATAATCTTCATATTTGTCAATTCGGAATACGTATTCATGCT
ATGCTCCCGGCTAGGAGCTTTTTTCCTCCCCCAGATCGCCGCGAAGGACCACGTCAGATGGAGCGTTTGG
GCCAACGCTAGATCAGGTGTTTAAGCGCATTCTCAAGTCGTCTTCAAGCAATGAAGATGTTAACATCCTA
TTGGGAAGCAATGACAACATAATTGAAGACGAAGACGTGAACTTGCAGGGCCGCAACAAGGGCCATACCG
GAGGTCCATATATTAAGGACCAAGATCACGGCCGCGAACATCCCGAAATCGAACTTAGGACCTTGACAGA
CTTCGCAGAATTTGTCTATGTAAGTTCGTGGGCTTTAGCACCGTTCTCAGAGGGAATTATGGACTCTTAA
CTTATATCATTGGAGAGTATTCTTGAATTTCCCCACTACATACTGGATAATTTAAGCACGATACACGAGG
TAACAAGTGCGTATACCAGGCGCGATATGTGCTTGAGTTAATTGTTATCTCATAAGGATTAAGTGCATTT
AAGTATATTGGTTATGCCCAACCCTGATTCGTGATCCTATGGCCAAATATGCATAGTTTCTCCCCCCCCT
CAGCTCTTGAGAGGCATTTACGAGTTAGACGAAGAGCTATCTGAAGTTTACGAGGAATGGTCATTCAACT
GGGAACGGGAGCCCGTGCTGAGCGGGATACAAGAGTGTGACGTAGACATCGTGCTCAACCTCGTGACCTT
CAGAGAGAAGTACCTTGCCGAGTGTGGTGAACTGTGGCGAGATTTGAAGGCCTGGTTCTTGACTCCACTA
TACAAAGACCACTTATTGATTCTACCGGTTTGCCAGGCTTACTCGGACGCTTCCAGCAAATTCGCCCAGA
TACTTATGGGCGAGTGACCACACTCTTGTGATATTGACTTGTGTTTAATCGCTATTTGATCTATGGTCCA
TAAATAGCTCGTGCATATAGCCAATTTCTATTGTAATAATCCCAGATAGATCGCGTGTGATGCCCCGTAG
AAGCAAACAAATCGCGTGAACTAAATAATCTGATGGTCCTGATTTTGCGTATATCTATTGGTATGGAACC
TGGTTCGGAGCTCATAGGATCACTATTATAGAATTCACTAATGGTAGGATTATGTGTCGCCGTCTGTACA
ATAAATTTAGAACAAGGTTCATTTTCGGAGTAGTAACGACTGTCGAAGAGGCGTACAAGTTTAAGCAATG
TATGGTTTCATATTTGTCTACACGATATGGACCTGGTATACTTCGTAAGTACATTCTAACATATACCGTT
ATGGCACGAATGAGCCTAGCCCGATGGAGAGGACTAGAGTGAACTATGTTAAATCAGAGATAATTTTCTA
TCGGTCATTCGTTAGAAGTATCGTTAGTACGCTATTAGAATGACTCTGCCCATACCTGGAGCCATTTCTA
CCCGCATGCATTAGCAAAGACTGTATGGCTGTAAATATGATTTCGTACGCCAAACGGCACACTGTAAAGG
GGCAAGTACGTTACACCTCGAATACATGGATTCACTGTATATGCTATTTCTTGTG
>BVG_C05.2 Canis lupus familiaris targeted reference contig, locus BV-05, 4461 bp
ACATCCTTATAACTAGAAAATAGCCGCTAGCAATAGGGGCTCTGTCGAATTGTAAGCCTAGTAACGCCCA
TGGGTGTTGGTGCACTCCTTGACTGTATATGAACCAGGCCAGTAACCATTTAATATTGCCTCAAGTTATA
AGAATTCTTTCTGCAACGGGGGCGAATAAATTATTCAGTTGAAATCTACATGGTCATCAAGTGAAAAAGG
AATACCCTAGAACTAACTTTTAGGCCACGAGATTCATTTCAAGCATCAAGCTAGAAGACGTCAGGCTCAA
GATGAAATAGGGCGTATTGATAAACCATGGGTGTCTACTCTGGTCAATTATACGCTTCCCCCAAAAATCT
TTATGACTAAGCATAAAGATACGGGCCCGTACACGGAGTTTGGAACTGCATTTATTCTGACCAAAGAATT
GTTCATGTTGTAAATCGTCGTCGATGCTAAATCTTCGGCTCGGGCGCTATACCTCTTTCGATAATACGCA
CGCCATTTATAGATAGGTATGTTATATGACGCTATACACCGAACCGAATTAACGTGTGTCTGTCGGGGAG
CTATTAAAGGGCTATTAGGCAATCTTATTAATTGATATATTGTAGGTCTAGCCCTTTAACTCGATAGTTT
TGATTCTAACGCAAGTCATTATCATCTTCCCGGAGATAGCTTGGCTACTTTATGCTTAAGTGCGTCAAAC
TGATGGACTAGAGCTTGAGCTAAGTACTCTGTAATATTATCCCAGGGATTGTATGATAGAGACGCGGCCC
GGATCAGGCCACGCTGAGGGGAAGAGAAAATAATTATTTCTCTACACGGAGGGCCACTTGAGGATTGGCA
ATTGCACTATTGATTCAATGTGGGGAGAGCGCAGGTGTAAAATATAATGTTCTCCGCATATGTCTGAATG
CAGGCGAGCGAACACTAATCGCAGGGTCGTTAGTTTCCCACCGTTAGCAATGTTTATATAGGATCCCGTG
GGGCGTTCCCCGTCATCGTATCTTAAGGCCCATGTCTTACTTTTATAGGCTGCGATGTTCCGTAACCTGT
TCTTAAGGAATTACCCGTCATGCGTACACTGCGTCTATTCGACCAAAGCCGTAGAGTCTCTAGCGGTAAA
CCATAGCCATTGTACCCGTTTAGTCATTCTTTGACCAAAACATCAAGTGTGGCATTGTGACTCTCATAAA
TAGTTGTAAGTGGTTTCTTTATATAAATATAACATCGTCTGAAATACCGCCTACCATGTTGACATACACC
AAGTAATGGGAAGTAATAATTTCGCTCACGTCGACCGCGACCTCCGTGGAATTACCTATCAGAACAAGGT
GAAGGATGAGTCGCAACTTTGAGGCGGGCTTGACAAACCCACCCTCTTCGGCAATCCATTGCTTTACTTT
AACGCAATGGGACTTTGTGACATCCGTCTTAATCTGCCCTTCCATCACGTTGGCGGTTCGTTTGTCGTGC
TGGAACTGGGGAGGAAGAAAAAGAAATATTCATACGGAATTTTATATTATTCAAAATATATTGAGACTCA
AAAGGGGAACTCTGAGTTACTGTGGTTACACAGAACCCGTAAGAGGCTGGGTTCTAACATACCGTGTTTC
TAATGTGCAGATTGGGTCCTACGACCCAAATTGCAAAATAGTTATAATCAAAGCATAGGGTCTTAGCTTT
AGTAACTTTTTGATATATGCTTTCACCGGAAATACTCAACTGAGTCTTGCCTGCAGATTTTAGGTGAAAA
GGTAACCGATCCTGCGGTTTCCGATGCCTTCAAAACTGCCTGCTCACTAACAACTCGTGTTCGAAGTATC
GGGTCACAGCCAACTGCTTAGATTCATCGTCAACTTCATCGGGCTCGAACTTCAGCATAATGTAGGCAGC
CTGCTTGGCTCGTGCGTCGGGTGTGATAATCTTGCCGTACACCTCCTTACAGACCTCCAACTGGACAGGC
GGGTTGACATTGTCCAGATGGCACTGCTTTAACGAGTACACCGCGTCGTTCCCATCCTTCTGAAGAAGGG

… (the rest is in the original file)
```

## panel\_loci\_and\_catalogue.xlsx

[Open the file](inputs/panel_loci_and_catalogue.xlsx) · Excel workbook, 8 KB

**Sheet: Loci**

| Locus | Test | Inheritance | Contig | Contig sequenced from | Transcript | Earlier transcript | Strand | Named by (to 2610) |
|---|---|---|---|---|---|---|---|---|
| BV-01 | Early retinal degeneration, type 2 (ERD2) | Autosomal recessive | BVG\_C01.2 | Labrador Retriever, R-01 | BVG\_T01.2 |   | + | VarName 1.3 |
| BV-02 | Lysosomal storage disease, panel form (LSD) | Autosomal recessive | BVG\_C02.2 | Beagle, R-02 | BVG\_T02.1 |   | - | hand |
| BV-03 | Ichthyosis, recessive (ICH) | Autosomal recessive | BVG\_C03.3 | Golden Retriever, R-03 | BVG\_T03.2 | BVG\_T03.1, replaced 14 Mar 2022 | - | hand |
| BV-04 | Factor deficiency bleeding disorder (FDB) | Autosomal recessive | BVG\_C04.2 | Whippet, R-04 | BVG\_T04.1 |   | + | VarName 1.3 |
| BV-05 | Juvenile laryngeal neuropathy (JLN) | Autosomal recessive | BVG\_C05.2 | Boxer, R-05 | BVG\_T05.3 |   | - | hand |
| BV-06 | Neuronal ceroid storage (NCS) | Autosomal recessive | BVG\_C06.2 | Standard Poodle, R-06 | BVG\_T06.2 |   | + | VarName 1.3 |
| BV-07 | Mitochondrial sensory ataxia (MSA) | Maternal (mitochondrial) | BVG\_MT.1 | Beagle, R-02 | none (m. numbering) |   | + | VarName 1.3 |
| BV-08 | Cystinuria, type 1 (CYS1) | Autosomal recessive | BVG\_C08.1 | Labrador Retriever, R-01 | BVG\_T08.2 |   | - | hand |

**Sheet: Catalogue**

| Cat. no. | Locus | Reference as published | Name as published | Protein as published | Notes | Added |
|---|---|---|---|---|---|---|
| K01 | BV-01 | BVG\_T01.2 | c.633C&gt;A | p.Tyr211\* | Founder variant, Boykin Spaniel and Boxer lines | 2019 |
| K02 | BV-01 | BVG\_T01.2 | c.784C&gt;T | p.Gln262\* | Single kindred | 2021 |
| K03 | BV-02 | BVG\_T02.1 | c.400\_402delGAA | p.Glu134del | Loss of one Glu from the acidic tract; enzyme activity 4% of normal in homozygotes | 2018 |
| K04 | BV-02 | BVG\_T02.1 | c.571C&gt;T | p.Gln191\* | Australian Shepherd, Border Collie | 2020 |
| K05 | BV-03 | BVG\_T03.1 | c.385C&gt;T | p.Arg129Trp | Golden Retriever; segregates with disease in 3 litters (9/9 affected homozygous) | 2016 |
| K06 | BV-03 | BVG\_T03.2 | c.555\_556insCAG | p.Leu185\_Gln186insGln | Extra Gln in the coiled coil; Standard Poodle | 2023 |
| K07 | BV-03 | BVG\_T03.2 | c.617G&gt;A | p.Arg206Gln | Reported once, homozygous affected | 2022 |
| K08 | BV-04 | BVG\_T04.1 | c.755G&gt;A | p.Arg252His | Whippet, Australian Shepherd; temperature-sensitive loss of function | 2021 |
| K09 | BV-04 | BVG\_T04.1 | c.597-47A&gt;G | aberrant splicing (RT-PCR) | New acceptor 47 bases early; frameshift on RT-PCR | 2024 |
| K10 | BV-05 | BVG\_T05.3 | c.628G&gt;A | p.Glu210Lys | Boxer; common in the breed, carrier frequency about 1 in 4 | 2017 |
| K11 | BV-05 | BVG\_T05.3 | c.835C&gt;T | p.Arg279\* | Single family | 2022 |
| K12 | BV-06 | BVG\_T06.2 | c.277\_278delCGinsTA | p.Arg93\* | Two-base change; Australian Shepherd, Standard Poodle | 2020 |
| K13 | BV-07 | BVG\_MT.1 | m.5637C&gt;A | p.Ser122\* | Border Collie maternal line | 2023 |
| K14 | BV-08 | BVG\_T08.2 | c.2T&gt;C | p.Met1? | Australian Shepherd | 2021 |
| K15 | BV-08 | BVG\_T08.2 | c.454\_455delCT | p.Leu152Trpfs\*8 | Boxer, Whippet | 2018 |
| Maintained by L. Montgomery. Last reviewed 11 Aug 2026. Variants are entered the way the source wrote them. |   |   |   |   |   |   |

## panel\_transcripts.fa

[Open the file](inputs/panel_transcripts.fa) · FA file, 12 KB

```
>BVG_T01.2 locus BV-01 mRNA, 1413 nt, CDS=119..1177
TTGGTATCGGCCTCGCCTCTCAATGTCGCCTAGAGTGTGAACCGTCCACCGAAATTATTGCCTCCGGACC
GGCTTTCAGCTAATGGCACTGGGTCGACATCGCGCGATGTGCGCCACCATGTTCGCCGGACCGTACTTGA
TATCCTCAATTCGCCCAGCCAGAGTGCCCGTGAAGGCGAGGTCGCTGCGTTGGTACATGGAGTTTAAAGT
TCCCACACGGACTGTTAACGACAACATGAAGGCCCAGAAGTACGCGCAGATCTGGTACCGCGAGGCCGAG
TTGCCGGTCGCGCGCCGTACAGAAGCTTTAGACCGCTGGACACCCAGGGACGAGAGCTGTGACGCCGCGA
GATTCAAGATTGCCCTTTCGGTCGCTTTAGACACGCACCTCTCGTGTCACACACATTGGAGCAAGAACCG
CAATGTGCTGTTCTACGAGCGCCTTCACGTAGGAAGCGCGACGTTTAAATGCGTTTATCGGGCGTGGAGG
CACCTATTCGGCTTCAAGTTTGACTATGAGAACGACGCAATGAGCAATGTACCTGAACATAACCACTATA
AGCGACACAATGCCAGAGACAGACAGTGGTACAATTACTCGGAGAGATGGGAGGTGCGTCCAGTCCAGAG
ACATGGCAAGCAGGACGAGACGGGTAGGCGGCAGCCCGAGGCTCATGCGCGAGCACACCCAGGCGACCTG
CACGAAAGGGAGGGCACGGACAATGACCATGAGAAGTTAGACGCCTTCTACGAGCATAGCGTATTCGTGA
AGCACGGCTCCCTGATAATTGCTTGCTTCGCAAAGAACGATAGTGTAATCATGTCCGTACCGGAGTATCC
GTGGGAAGTTGCCCATTTGGCGTTGGTTGGCAGCGAGCTACTGAGCGGCAGTAACGAGATGCAACTTGTG
GTCATGCCATGCTCCCTCATGGCTCATAAACATCGAGACGGTGGACCTGTTTCGGAGATGGAATACGGTA
TCGCGTATGATTTGCAAGACTTGAATACCAAGGCGTTTATTCCAAAGGTCTTCTATTACAAAGAGGCGCT
TAACTGTTATTGGGAGAAAGGCGGAAGCGAGCCTTTCACCTTGTCGATGAGCTGCGCTTTGAAGGAGCTG
GGCCGTGTGGCCACGGTGATGCTGTTCCAGGATTTGGTTGTCTTCTCTCTTGTGTGAAGTATTAGGATTT
GAGGGATAAAGAACCCTCACCTCCCCGATTGTCTTAGTATGACCATTATGTTTGTCAGACCATACGCGCC
CAGGTAATCTTCAAGAAGCAAATACCTGCATACAGTTTATGTCGAAAGTTAGGAAGTGGCTTTCAAAGTC
AACATAGGCATTCATTACTTAAGTGATAGGAGTCAGGAACTGTCCCGTGGATAGATGAATAAAAGCGACC
GTTCAACTCACAC
>BVG_T02.1 locus BV-02 mRNA, 1641 nt, CDS=75..1331
AAAAACCGTACACCGAGCCCGAGCCCTATGTGCGTTGTTTCGCGGGGGACGCCGAGGGGGCTACAAAAGC
CACCATGCGTTGTGAGCAAGACGAAATTTACAGGACGGAGTTTAAGCACGATAGAAAGGCCGATTACGGC
GCGGCAGTGTCAGCCTGCTCTATCGTGGCCGCACACTACCTAACCTGGCTCTTATCCGAGATCGACGCCG
GGTCACGAATGAAAGTGGGCACCCACGCAGGGCACAACAGCGCTAATGAGCGGTGGTATGACAAAAACTA
CTCGCTGCGCGAAGATGCGGATACGAATGGCCTGCACGTGGACCATAAGCCACTTGTGGATCAACCAGCC
TACGGATGTGACGCGGAGCCGTGTCGCATCCTGACAGGGAATGCGATCGAGAAGCAGCTCTTGCAGATAT
CGGTATCTTGCATAAACGGCAACTTTGTTATCCTTTCAATAGGTTATGTGCTGGAAGAAGAAGAATCCGA
ACAGACCAAGATGGTTCCCACTCAGGCTTTGCGAGAAATTCTGGTCAGAGGAGGCACCTCGGTGCCGCTT
TCCATTATAAAGCCCTCGTGGAACCTTGTGTGGCCTTGTGAACTTGACACGCTGTTGTGTCCCAGCCCAG
ACCGGAAAGGCGTCCAGTTCGCCACTACCAAAGTCCGAGAGGGACCCAAGATTGCTTTAGCGACTTTGGG
CAACGGATCGAAGGGCTGTTCTGAGCCGTTAGCGCTTCTAATAAACATAATCCTTCAAGGCTCGCTGCGC
CAAACAAGTTGCTTTGTCATCCATGGCTCCTCTTCAGACGAGGTCGGGCAGAGAGTTGCCACGCGGGAGA
ACACCTACATATGCGAAGTGGGCGCTGGTCAGCCGGTCGTTTGTACCCAGGAGTCCACTACCTTCAAGAA
CGGTACCGCTATCTGGGAGAAGGGCGAAAGAAAGGCGAGGAAACCGCGGTCGGGCAACGAACTCAACCAC
AAGGTTAACGGGAACAAGTTGTCAGGCAAGCTAGCCCTAACCGGGAACCACGAAATTGGACACAGCAAGG
ACGAGAGCGTCTACCTGCCGAAGGAGCTGGTGCATCTAGTCTTATTGCTCTTGAGATCGGGATCACTGAT
GCTAAGCACCGAGCTATTTACATCCAAACCCAAAGGCTACGGATTCAACCGCAGCATCTCCATCCCGTCA
ATCCTTCGTATCTGGTTCTGCATCAGTGTCACGGCATGCCATATCAATGGTGACGAGGTCACGAAGTACA
CTAAGGATGACACACCGTGGTTCGAACCCGATATTAACGAGCCTGATACAGTAACTGCCAACGACCCGTG
ACGGCATTACATAATAGAATACGTATTACAATTGTTTTTGTTGATTTCGTGCAAAGTGCTTAATTCACCT
ACAGAGGAGGATCAGTTGTCCCGACGGAATCCACTCCATTGTAAGTAATTAAAAAGATGAGATCCAGTTA
CAGGCTACTATCTGACCCACTACAGCGCGCTAATTCTTATTCGTGAGCTCCCAAACTACGGCTGGCACTT
ATTATTTGCTTACAGTGCACAACATAACTGAAATTCATAACGCAGCGTCGACCTAGACGAAATGGTTAAG
GTAATAATAAATCTGTCTTGTAGTTAAGCCA
>BVG_T03.1 locus BV-03 mRNA, 1349 nt, CDS=81..947
ACTGGGGAGGCGCGGTGGCAGAGCTAGGTGAGGAGGCTCTGGTCGTCGCCACCATGGAGATTGTCCGCCT
CTTCAGATTCATGCTCATGGAGGAAATGATAAAGTCCGCTACGCATGTCTGCCTAAGATTGCCGCAGGAT
GGGAAGCAGCTGGCCAAGAACTTCTTTGAAACGTTGTTCTTGACGTGGGTTGCCATAGCGGGATCCGGAT
CTTCAGGCATCTATGCCGAAGCACCAGCTCGGCGCTTTGAGGGCCAGCAAGACGGGCAAATGGTAGGGCG
GTTTGGGTTTCAGAATATCGACAAGTCTGTTGGGTTAGAGTTCATCGCGTCCGACTCCGAGATCAACTTC
CCTGCGTGGCGCCAACAGAAGAGAGAAATCGCCCAGTTAGGTCTCAGCAAGCATCTTCGCACCGAATACG
ATGCACCGCCCAATCTGCGGGACTCTACGAATTCAAAGAACGATCGGTTCATTCGTGTCACCGAACAGCC
CTCAGAGCCGCGGGCGGAATACGGCCTCCAGGACAATGAAGCATTTCCCAAGCAGTCGAACTTAGCCCGT
GCGTACATGACCGTCCTTGTTAAGAACGTCTGGGAGTACCGCCGTCTGCAGCAGGAGATACTCGCGCACG
AGCTCGTTGCAGCCATGCGTAATGATCAAGCCACGGTTCGAGAGATGCAACACAAGGTTGTCTTGCCGAA
TGTGAGGCCGAACACCGCGTTGGCGGAATGGGAGCCGAAGTGCCGATGTCCCGCCTTTCGCAAGGACGAA
TTAGTACCTTACACGCGCTTCAAGGGTCAGCCTACCTACTGCGAGTTAGAAGAGCAGGTCCTCTTCATCG
GGCTTGTGGGTGATTTACTGGCTCACACAGAGCCGGTTGGCTACGCGGCCGCTACAAAGGAGTCCGTCAT
CGTCCTGATACTAAGCCTCGAGGTCAATGGCGTGTGATGAATAATTTCTAAATGTTAGATCGAGAAGATG
TATCTCTCCTCACTAGCGAATTTTGGCTTTTATCCGTAGTAACTACATTTACTGGACTGCCGACGCTTAT
GCGTTCCTTCCGCAAGATCACCTCCTAATAAAGAAAACTATATGTGAAGAGCTGACGCGTCAAGCGACTC
CCGGTTTGACTTTTCGGACTTTTACAGAGGACCTATCCTTCATGTATTAAACTGCTGGAGAAATAATCAC
CGATTTGATATTATTGTAAATTTCAAGGTCCCATTCTCGTATGTTCGGAAAACTAGTGTCCATTTCTGCG
GGAGACACTTTCTTTAGCTGAACACTCCGATTTCTCACCGCTGAAAAATGGCAGAGATAGAATAATAAAA
GAATCGGATTTTGTTTAGG
>BVG_T03.2 locus BV-03 mRNA, 1387 nt, CDS=92..985
GCCGTTCTTCCACCCCCGGACCGCAACAATGACGCATCACTGGGGAGGCGCGGTGGCAGAGCTAGGTGAG
GAGGCTCTGGTCGTCGCCACCATGGAGATTGTCCGCCTCTTCAGATTCATGCTCATGGAGGAAATGATAA
AGTCCGCTACGCATGTCTGCCTAAGATTGCCGCAGGATGGGAAGCAGCTGGCCAAGAACTTCTTTGAAAC
GTTGTTCTTGACGTGGGTTGCCATAGCGGGATCCGGATCTTCAGGCATCTATGCCGAAGCACCAGCTCGG
CGCTTTGAGGGCCAGCAAGACGGGCAAATGGTAGGGCGGTTTGGGTTTCAGAATATCGACAAGTCTGTTG
GGTTAGAGTTCATCGCGTCCGACTCCGAGATCAACTTCCCTGCGTGGCGCCAACAGAAGAGAGAAATCGC
CCAGTTAGGTCTCAGCAAGCATCTTCGCACCGAATACGATGCACCGCCCAATCTGCGGGACTCTACGAAT
TCAAAGAACGATCGGTTCATTCGTGTCACCGAACAGCCCTCAGAGCCGCGGGCGGAATACGGCCTCCAGG
ACAATGAAGCATTTCCCAAGCAGTCGAACTTAGCCCGTGCGTACATGACCGTCCTTGTTAAGAACGTCTG
GGAGTACCGCCGTCTGCAGCAGGAGATACTCGCGCACGAGCTCGTTGCAGCCATGCGTAATGATCAAGCC
ACGGTTCGAGAGATGCAACACAAGGTTGTCTTGCCGAATGTGAGGCCGAACACCGCGTTGGCGGAATGGG
AGCCGAAGTGCCGATGTCCCGCCTTTCGCAAGGACGAATTAGTACCTTACACGCGCTTCAAGGGTCAGCC
TACCTACTGCGAGTTAGAAGAGCAGGTCCTCTTCATCGGGCTTGTGGGTGATTTACTGGCTCACACAGAG
CCGGTTGGCTACGCGGCCGCTACAAAGGAGTCCGTCATCGTCCTGATACTAAGCCTCGAGGTCAATGGCG
TGTGATGAATAATTTCTAAATGTTAGATCGAGAAGATGTATCTCTCCTCACTAGCGAATTTTGGCTTTTA
TCCGTAGTAACTACATTTACTGGACTGCCGACGCTTATGCGTTCCTTCCGCAAGATCACCTCCTAATAAA
GAAAACTATATGTGAAGAGCTGACGCGTCAAGCGACTCCCGGTTTGACTTTTCGGACTTTTACAGAGGAC
CTATCCTTCATGTATTAAACTGCTGGAGAAATAATCACCGATTTGATATTATTGTAAATTTCAAGGTCCC
ATTCTCGTATGTTCGGAAAACTAGTGTCCATTTCTGCGGGAGACACTTTCTTTAGCTGAACACTCCGATT
TCTCACCGCTGAAAAATGGCAGAGATAGAATAATAAAAGAATCGGATTTTGTTTAGG
>BVG_T04.1 locus BV-04 mRNA, 1576 nt, CDS=134..1288
GCCCCTCCCCCTACTGTCGATGTTCTACTCGGCGGTCTCATCCTTTTCATGACCCGGCCTTCCGCTCAGC
GAGGTTTAGTCTGGGCAGCTCATTGGCAACCCGTCGGCAGACCGGCGTAACATCGGCGCCACCATGGACA
AACTAGTGAAGGTCTATGTCCGCGCTTCACAAGCAGAGGCAGACGTTCTCGAGGCTGAATCGTTGGGCAT
CGACCACAAGAGCCTCTCTGTTTACCACTATATCTACGTCTTAATAGATCTCGCGGTCTGGCAACCGCGT
GCTTACTATTGCGCGTACTCCGTGATACTCCAGTACATCTACGGATGCGAGCACCAAACGGTCCTCCCGC
AGGTGGCAATCAGGAAGGTGCCTAGGCTCATGGTGCCCACGCCGTGGGACGTTCTTTGTGGCGTGAATCT
CTCTTCGACGGAGCCCCCCCTGGAGGAGCACGAGCAGGTCGCCCTGAAGTTAGTACCCATTCAGACCGTC
CACACCCGAGACAAGTACACTGTGACGTGCCAACATGTGGAGTGGCTCCTATTCGAACAGGAGGGACCGA
GGCCACTCCGGGCGGGTGACATCGACGGCACTAACTACTGCTTTCGCACGGAACCCGTAGATGGGAGGAA
GGAGCACTTTAAAGCGAACACGGTGGCATCTGTGATCTCCTCGAACTCGCTATTATGCTGTCCCGCGTAC
AAACCACTCGCTCGAACTCAGGTCGGAGAATCGCCGCGAAGGACCACGTCAGATGGAGCGTTTGGGCCAA
CGCTAGATCAGGTGTTTAAGCGCATTCTCAAGTCGTCTTCAAGCAATGAAGATGTTAACATCCTATTGGG
AAGCAATGACAACATAATTGAAGACGAAGACGTGAACTTGCAGGGCCGCAACAAGGGCCATACCGGAGGT
CCATATATTAAGGACCAAGATCACGGCCGCGAACATCCCGAAATCGAACTTAGGACCTTGACAGACTTCG
CAGAATTTGTCTATCTCTTGAGAGGCATTTACGAGTTAGACGAAGAGCTATCTGAAGTTTACGAGGAATG
GTCATTCAACTGGGAACGGGAGCCCGTGCTGAGCGGGATACAAGAGTGTGACGTAGACATCGTGCTCAAC
CTCGTGACCTTCAGAGAGAAGTACCTTGCCGAGTGTGGTGAACTGTGGCGAGATTTGAAGGCCTGGTTCT
TGACTCCACTATACAAAGACCACTTATTGATTCTACCGGTTTGCCAGGCTTACTCGGACGCTTCCAGCAA
ATTCGCCCAGATACTTATGGGCGAGTGACCACACTCTTGTGATATTGACTTGTGTTTAATCGCTATTTGA
TCTATGGTCCATAAATAGCTCGTGCATATAGCCAATTTCTATTGTAATAATCCCAGATAGATCGCGTGTG
ATGCCCCGTAGAAGCAAACAAATCGCGTGAACTAAATAATCTGATGGTCCTGATTTTGCGTATATCTATT
GGTATGGAACCTGGTTCGGAGCTCATAGGATCACTATTATAGAATTCACTAATGGTAGGATTATGTGTCG
CCGTCTGTACAATAAATTTAGAACAAGGTTCATTTT
>BVG_T05.3 locus BV-05 mRNA, 1357 nt, CDS=67..1086
TCGCGGGCAAGGTGCTTACTAATTCGGCTTGACGCCCGACTCACGCAATGCGGAACGTCCGCCACCATGC
TGTTGGATAGCAACGGCAATATGTTAGGTGATAATAACTGTTCGATCCCTGATGGCACCAGGCACGTCGG
TAACTGTTTGTACGCTGAGAAGTATTGCGTAAGTAGCAGGGAGGCTGCAACATTCGTGGACACGCCGCTC
GAGAAAGTTAAGGAGTCGCGCGAAGAGTCCGTGTGGCTAGACAAAGGCGCGCGAGACACCTCTATCAACG
TCCTCACCAGGTTCTTGGAGGTGGACACCGGGCGCACGTTGAATTCTATTTCTAAGCCGGGCACATCTGA
ATATATATTTGTGGAGGCGTGGCCTGAACAATTCGAAATCTCCAATGCGGGAGTCGGCTCCAGCGATGTT
GCCATTGGCCAGATGAAGATTAAGCGCGAGAAGATTCAGCCTCGCATTAAAGTGATCTTACCCACGCTCT
TGGAGTGGAGCAACATAGTGACCGAAGTCAAGTTGTATGTGCCAGAGGGCGGGTCCAAGGATGGGAACGA
CGCGGTGTACTCGTTAAAGCAGTGCCATCTGGACAATGTCAACCCGCCTGTCCAGTTGGAGGTCTGTAAG
GAGGTGTACGGCAAGATTATCACACCCGACGCACGAGCCAAGCAGGCTGCCTACATTATGCTGGAGTTCG
AGCCCGATGAAGTTGACGATGAATCTAAGCAGTTGGCTGTGACCCGATACTTCGAACACGAGTTGTTATT
CCAGCACGACAAACGAACCGCCAACGTGATGGAAGGGCAGATTAAGACGGATGTCACAAAGTCCCATTGC
GTTAAAGTAAAGCAATGGATTGCCGAAGAGGGTGGGTTTGTCAAGCCCGCCTCAAAGTTGCGACTCATCC
TTCACCTTGTTCTGATAGGTAATTCCACGGAGGTCGCGGTCGACCGTGGCCTGATCCGGGCCGCGTCTCT
ATCATACAATCCCTGGGATAATATTACAGAGTACTTAGCTCAAGCTCTAGTCCATCAGTTTGACGCACTT
AAGCATAAAGTAGCCAAGCTATCTCCGGGAAGATGATAATGACTTGCGTTAGAATCAAAACTATCGAGTT
AAAGGGCTAGACCTACAATATATCAATTAATAAGATTGCCTAATAGCCCTTTAATAGCTCCCCGACAGAC
ACACGTTAATTCGGTTCGGTGTATAGCGTCATATAACATACCTATCTATAAATGGCGTGCGTATTATCGA
AAGAGGTATAGCGCCCGAGCCGAAGATTTAGCATCGACGACGATTTACAACATGAACAATTCTTTGGTCA
GAATAAATGCAGTTCCAAACTCCGTGT
>BVG_T06.2 locus BV-06 mRNA, 1317 nt, CDS=103..1098
GGCCGCGCTACGGAGCGTCCCTTTGGTCTATCGGGCCACAGCGCCCTCGATCGCGAGTGAGTGGTATTAG
CGGATATAGGTGCTCTCAAACGGACGGCCACCATGCCATCGCTGTACCACTTGGACAAGCCCAGCCTCGG
GCTTGTTTCTTTCCAAATACCCTTTGATGACCAGGAAACCAACACCTTCGCTCTGGTCGCCTGGTTCAAG
GAGTTGGTCGAGCTTTGGTCCGTCATTGAATTGTACTTGTCCACTGAAGATACAGGGTCCGGCCCGATCA
GCAGGATGGACATCTTCGCTGACTGCAATTTCGACGGGAAACATGAATCCTTATCCCATCTCTCGCCCGA
TGCTAAGTTTACCTTTAAATTTAAGGACCGGTTCACCTCGCCACTTAGCTTGAATATTCCCGGAATTCGC
AGAGACTCTCTGTCCAGGAGTGACGAGCGCCTAGGCGCCATGGAAGAGCAATCGCAATCGAAACACAAGT
ACATCGGATTAGTTGAGCTTCCATTCGCGTACTTTGGCACAACTTTCAGCTGCAGATCTGCTTGGTTCTC
CCTGCCGGGCGGAATAAATGTGCACATCGATGGGAGAAATCGCCGTCACCCGCAGTGCACCGTACAACAT
CAAGAGCCCGTGCTCGAGAAGGCGACGGACTTGGAGGCTGTCAAGCTCACCGATAGTTTCCTGAGACTCT
TATGTATCTCGCTCATAGTCAAGCACGCACTCCAGGCTACGCAAGATAGCATTGCTCTATGGCTAATCGT
TAGTGCATTCTTTAGAGATGTGCCTGGCCGATGGTCGGTGCCTTTCAAGGCATACACCGGGACGCGGTAC
TTCGCAGGATCGATCTCACACGACATGCAACTTACGGTGTTCAATAACTTTCTTGGCGTAGATGAAGGCA
TCGGCAAATTGGCCATACACCTGGTGTCAATAATTAGATTGCTCTTGACGGCAGATCACGGCCAATACAC
ACATATAGATGGTCTCCAGGACGAAGATAACAAAGCGTCGAAGCTTGGACGGAGTTGGGAATTTGGTGCG
GGTAACTCACGCTGCGCGGACATCCTCAAGGGATTACCGGCACCCTGAACTTACCACAATTGCAGATATA
ATTCGTTTATTAACGTTTTCCAGTATAAGTATAAATTGTTTCGCCCAGTTACATTCAAGTCCTCCTCTGA
CTTGTTTCAGTTTATGACAATACACCATCCTAGGTGTTAGTTGATCAGTTACGGCTTTCTATCAACGAAA
GTAGTGAACGGCGTAAGCACCCACTGACCCTAATAAAATCAGTCTAGTTTTTCGATG
>BVG_T08.2 locus BV-08 mRNA, 1350 nt, CDS=89..1006
AGTTTGCTGCTCGGGCACGCCCTCACTCAGTGGTCCGCTTTGACACGGATAACACGACATCCTCGTCTTG
AGGCCGTTACTTGCCACCATGAACAAACCGATGGACTCTCTCAGGCTCAAGCAGAATTGGAACTTCACAC
TTGTGATGGAAGGCGCCAATTCCAGGCCCTGTTCGAACTTCGTAGGGAACGATCTACCCGAGGCTCCTGA
TTACAAGGGCTGGGACTTATACCTATTGCCCGTTCTCTTGCTTCGCATCCTAATGCCCGACGCGTACGGA
TTCCAAGAGGGTTGCAAGTTCGTCTCTGCAAGTGGTGACAGCTGGGTGGTAGTCATCAAGCTAATTAATT
CTTTGATTACTGCTGCCTATGAAGCCGCAGGGATGGACCCTGGTCCGGGTTGGGCAGCGATGCGAGAGGC
CATAGGTCATCGAATGGGTGGAGACTTCCAGATACAGGATGGAGCTTTGCCTTATGGCACCGATAATGGG
CCGGACCACTGCTTAGAGCTGTTCATGAAGAATGTCACCTCATTGGTGACTCTCTCTGGACATACTGCAG
TGCCTAGCCCTCGGATCCGGGATAAGATGCCATTGCTGTCTTGTACTCCTTCTGTGGCGTTTCGGGCCAA
GTTCAGCTACTGGTGTCCGGCTAAGATTAAGTGCGATGGTATAACCAGAGTAATCCGCCCAAAGGACTTG
CACGTCAACGTCGCGAGCTTGCACGAAGAGTACTCAGGCAAGATAGACCAAGTCAGTCGAGAAGTAATCG
GCCGTTACGTCGGACTGAAAAACATACGCGCCATGGGTCTTCGGGATGAGGTACACAACGGGCCCTTTAA
GGGTCACACGGCCGCGATCCACCAATGGGCCGGTGAGAGCACGGCGGAGCACATTCACAAGCAGGCCGAG
GTTGGGACGCTCCCACGCTCACACATAGACGATAAGGGTTGCACCGAGGTTTCCGCCGATCACGATGTGA
TATGGGAACAATCCCGGCATATCTGAACAGTTGTATACCCGGAGTTGATTAAGTATGAACGGTATATTAG
ACTTGAGCAGTGAGTCTTCTAGAAATATACACAACTAAGACTTATAAAGTGCTATAAGCTAACTGGCACT
AGCGAAAGCTCAGCTCACCTTCTTACAAACCTTTCGAGTAGAGCCAAACTGTGGTATGACATGAAACGGA
ATTTTAGGTATTGATAGTTAATAATATCGAAACTTTTCAAATCTTTAATCTGTGACGATATCTAGGGATG
ATCCATTCTCCTTACTCGGAGCTATGGAGAACCGTCGCACCATTACTATGTTGACGAATTCACTAATAAA
CGAGTTGTCCTCTATATAAG
```

## varname\_1.3.html

[Open the file](inputs/varname_1.3.html) · web page, 35 KB

```
VarName 1.3 - Blendon Veterinary Genetics 

 VarName  1.3 

 Paste the batch VCF (header line with the dog IDs included) and press Name.

 Name   Clear
```
