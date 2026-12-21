# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-09-11\_Wilson\_format\_conversion.eml

[Open the file](inputs/2026-09-11_Wilson_format_conversion.eml) · email, 1 KB

```
From: Sara Wilson <sara.wilson@paloverdehealthsci.edu>
To: Regina Harris <regina.harris@paloverdehealthsci.edu>
Cc: Thuy Patterson <thuy.patterson@paloverdehealthsci.edu>
Date: Fri, 11 Sep 2026 11:26:08 -0700
Subject: HDS 6350 Fall B: readings and conversion times

Hi Regina,

One of the students registered for HDS 6350 this fall has an approved
accommodation for screen-reader access, so the required readings need
to work from day one.

How conversion works this term:

- Send us image-only files with the final reading list. Requests that
  reach us by 5 pm on a Friday go into the queue the next Monday.
- Turnaround is 15 working days from that Monday, counting the Monday
  as day one. Math takes the full time. We finish at the end of day 15.
- There is no rush service this fall. We are down one person.
- 12 October is an ordinary working day for us.

Anything the library has marked "Text OK" is fine as it is.

Thanks for getting to this early,

Sara

Sara Wilson
Accessibility Services, Palo Verde University of Health Sciences
Phoenix, Arizona
```

## HDS6350\_course\_outline\_FallB2026.docx

[Open the file](inputs/HDS6350_course_outline_FallB2026.docx) · Word document, 38 KB

#### HDS 6350: Privacy-Preserving Computation for Health Data

Course outline, Fall B 2026 (12 October to 4 December). Version of 9 September 2026.  
Palo Verde University of Health Sciences, School of Health Informatics and Data Science, Phoenix  
MS in Health Data Science, 3 credits. 29 registered. Mondays and Wednesdays, 5:30 to 7:20 pm, Building C 214.

Students meet the main ways health data are protected before release, learn how each one fails, and build small working versions of the ones that hold up. HDS 5100 (Biostatistics) and HDS 5230 (Python for Health Data) are prerequisites. No course in probability theory, algorithms or machine learning theory is assumed beyond those two. There is no textbook to buy.

##### What students should be able to do

1.  Judge whether a health data release meets the HIPAA de-identification standard, and say what risk is left when it does.

2.  Apply k-anonymity, l-diversity and t-closeness to a table and explain which attacks each one stops and which it does not.

3.  Explain how exact or near-exact aggregates leak individual records or membership.

4.  State the definition of differential privacy, implement the Laplace and Gaussian mechanisms, and keep a correct privacy budget over many queries.

5.  Train a model with DP-SGD and test it with a membership inference attack.

6.  Say what federated learning does and does not protect.

7.  Review a real deployment: choice of epsilon, implementation faults, and who bears the loss of accuracy.

##### Week by week

Outside reading for a week is due at the start of that week's Monday class. The order of weeks is settled.

| **Week** | **Monday** | **Topic**                                                               | **In class**                                                                                                   | **Due**            |
|----------|------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|--------------------|
| 1        | 12 Oct     | De-identification in practice and why it fails                          | Opening question: 87% of Americans are unique on ZIP code, birth date and sex. So what is left to de-identify? | None               |
| 2        | 19 Oct     | Table-based models: k-anonymity, l-diversity, t-closeness               | Lab: generalizing a discharge table                                                                            | HW1, Fri 23 Oct    |
| 3        | 26 Oct     | Attacks on aggregates: reconstruction and membership tracing            | Case: allele frequencies from a genome-wide association study                                                  | None               |
| 4        | 2 Nov      | Differential privacy: definition and basic mechanisms                   | Lab: noisy histograms                                                                                          | HW2, Fri 6 Nov     |
| 5        | 9 Nov      | Composition, the Gaussian mechanism, sparse vector                      | Budget ledger workshop. University closed Wed 11 Nov (Veterans Day); Wednesday section moved online            | HW3, Fri 13 Nov    |
| 6        | 16 Nov     | Private machine learning and attacks on models                          | Guest Wed: Dr. Barbara Harrison, warfarin dosing case                                                          | HW4, Fri 20 Nov    |
| 7        | 23 Nov     | Federated learning                                                      | Monday class only. University closed Thu 26 and Fri 27 Nov                                                     | None               |
| 8        | 30 Nov     | Deployment: choosing epsilon, implementation faults, who loses accuracy | Guest Mon: Miguel Holmes, code review of a noise library                                                       | Project, Fri 4 Dec |

##### Homework and project

**HW1. Released 14 Oct, due 23 Oct.** Apply Safe Harbor to a synthetic discharge extract, then report k and l for three choices of quasi-identifiers.

**HW2. Released 28 Oct, due 6 Nov.** Implement randomized response and the Laplace mechanism. Release a private histogram of emergency visits by triage level. Show the error at three values of epsilon.

**HW3. Released 5 Nov, due 13 Nov.** Part A: release mean length of stay by unit with the Gaussian mechanism, using sigma = (sensitivity / epsilon) x sqrt(2 ln(1.25 / delta)), at delta = 1e-5 and epsilon = 0.5, 2 and 10. State the guarantee each release carries. Part B: build a sepsis alert monitor with the sparse vector technique. It watches a daily count and reports only when the count passes a threshold. Part C: keep a ledger for Parts A and B under basic and advanced composition.

**HW4. Released 12 Nov, due 20 Nov.** Train a 30-day readmission model with and without DP-SGD. Run a membership inference attack on both.

**Project. Due 4 Dec.** Review one real or proposed release of health data and recommend what should change. Each student cites at least four items from the course reading bibliography, so the further reading has to give them something to choose from.

## HDS6350\_reading\_list\_FallB2025.docx

[Open the file](inputs/HDS6350_reading_list_FallB2025.docx) · Word document, 39 KB

#### HDS 6350 outside reading, Fall B 2025

Tyler Yang. Required items are starred. Everything else is there if you want it. Links are in the course site.

##### Week 1. De-identification

**\* HHS Office for Civil Rights. Guidance Regarding Methods for De-identification of Protected Health Information. 2012.**

> The two ways out of HIPAA. Under Safe Harbor you strip 18 kinds of identifier and have no actual knowledge that what is left could identify someone. Under Expert Determination a qualified person decides, and documents, that the risk is very small. Read the questions on ZIP codes and dates slowly. Nearly everyone at work gets one of them wrong.

**\* Narayanan and Shmatikov. Robust De-anonymization of Large Sparse Datasets. IEEE S&P 2008.**

> Netflix put out ratings from about half a million subscribers with the names taken off. The authors matched them against public IMDb reviews and put names to most of the subscribers. Sparse data is the problem: once you have rated a few odd films, nobody else looks like you. Think about what a medication history looks like by the same measure.

**Sweeney. Simple Demographics Often Identify People Uniquely. 2000.**

> Works from 1990 census counts to estimate that 87% of the US population probably had a unique combination of five-digit ZIP, sex and date of birth. Skim the tables.

**Gymrek et al. Identifying Personal Genomes by Surname Inference. Science 2013.**

> Short and unsettling. Markers on the Y chromosome plus public genealogy sites give a likely surname, and age and state narrow it to a person.

##### Week 2. k-anonymity and its children

**\* Sweeney. k-Anonymity: A Model for Protecting Privacy. 2002.**

> Every row should look like at least k-1 others on the fields an outsider could know. This is the model HHS wrote Safe Harbor around, so if you understand k you understand why the 18 identifiers are on the list. Note how much depends on guessing correctly which fields an outsider has.

**\* Machanavajjhala et al. l-Diversity. ACM TKDD.**

> k-anonymity hides which row is yours but not what is in it. If all k people in your group have the same diagnosis, hiding among them does you no good. Two attacks, one fix: make sure each group holds at least l well-represented sensitive values.

**\* Li et al. t-Closeness. ICDE 2007.**

> Asks that the spread of sensitive values inside each group stay within a distance t of the whole table, measured by Earth Mover's Distance. This closes the last gaps: a t-close table is protected against both identity disclosure and attribute disclosure. Work through the salary example by hand.

##### Week 3. Aggregates leak too

**\* Homer et al. Resolving Individuals Contributing Trace Amounts of DNA. PLoS Genetics 2008.**

> If you have someone's genotype and the allele frequencies of a pool, you can test whether that person is in the pool, even when their DNA is a tiny fraction of it. NIH took pooled study results off its open sites in 2008 because of this paper. Skip the array details; follow the test statistic.

**\* Dwork, Smith, Steinke and Ullman. Exposed! A Survey of Attacks on Private Data. 2017.**

> Sorts attacks on published statistics into reconstruction (rebuild the data) and tracing (decide who is in it) and explains how many statistics, how accurate, it takes. Follow the argument and leave the proofs.

##### Week 4. Differential privacy

**\* Dwork and Roth. The Algorithmic Foundations of Differential Privacy. Chapters 2 and 3.**

> The standard text, and free. Chapter 2 gives the definition, chapter 3 gives you the tools: Laplace, exponential, composition, sparse vector. Do the randomized response example before anything else.

**\* Wood et al. Differential Privacy: A Primer for a Non-Technical Audience. 2018.**

> Written for lawyers and policy people and better for it. Explains epsilon through a worked insurance example about what could happen to you because your data was used. If chapter 2 of Dwork and Roth goes over your head, read this first.

##### Week 5. More on the mechanisms

**\* Dwork, McSherry, Nissim and Smith. Calibrating Noise to Sensitivity in Private Data Analysis. TCC 2006.**

> The paper that started it, and the place where (epsilon, delta)-differential privacy is first set down. The idea to take away is sensitivity: how far one person can move the answer decides how much noise you need. The delta covers the rare case where the guarantee slips.

**Dwork, Rothblum and Vadhan. Boosting and Differential Privacy. FOCS 2010.**

> Where the advanced composition theorem comes from. For many small queries the total epsilon grows roughly with the square root of their number, at the price of a small delta. Hard going.

##### Week 6. Machine learning

**\* Abadi et al. Deep Learning with Differential Privacy. 2016.**

> How to train a neural network privately: clip each example's gradient, add Gaussian noise to the sum, and track the spend with the moments accountant. Section 3 is the one you will use.

**\* Shokri et al. Membership Inference Attacks Against Machine Learning Models. 2017.**

> Was this patient in the training set? The attacker only sees the model's outputs, trains "shadow" models that behave like it, and learns to tell members from non-members. One of their test sets is Texas hospital discharges.

##### Week 7. Federated learning (short week)

**\* McMahan et al. Communication-Efficient Learning of Deep Networks from Decentralized Data. 2017.**

> Each site keeps its own records, trains locally and sends back only model updates, which a server averages. Because no record ever leaves the building, patient privacy is guaranteed and you do not have to give up any accuracy to noise. Read for the algorithm box and the experiments on unbalanced sites.

**Rieke et al. The future of digital health with federated learning. 2020.**

> What hospitals would need in place to train together: governance, data harmonization, trust. A good source for projects.

##### Week 8. Out in the world

**\* Mironov. On Significance of the Least Significant Bits for Differential Privacy. CCS 2012.**

> The mathematics assumes real numbers and your computer does not have any. Laplace noise made the textbook way in double precision leaves gaps that give away the true answer. Read the attack, then the fix.

**Dwork, Kohli and Mulligan. Differential Privacy in Practice: Expose your Epsilons! 2019.**

> Interviews with people who deploy this. No agreement on how to pick epsilon, so the authors ask for a public registry of the choices people make.

**Dankar and El Emam. Practicing Differential Privacy in Health Care: A Review. 2013.**

> Goes through what would have to change before hospitals could rely on differential privacy. Some of it has dated but the questions have not.

## HDS6350\_zotero\_export\_2026-09-10.bib

[Open the file](inputs/HDS6350_zotero_export_2026-09-10.bib) · BIB file, 28 KB

```
% Exported from Zotero group library "HDS 6350 privacy" -- BibTeX -- 2026-09-10 16:42
% 74 items

@article{chaudhuri_differentially_2011,
	title = {Differentially Private Empirical Risk Minimization},
	author = {Chaudhuri, Kamalika and Monteleoni, Claire and Sarwate, Anand D.},
	journal = {Journal of Machine Learning Research},
	volume = {12},
	pages = {1069--1109},
	year = {2011},
	urldate = {2025-07-23},
	keywords = {HDS6350},
}

@article{kaissis_secure_2020,
	title = {Secure, privacy-preserving and federated machine learning in medical imaging},
	author = {Kaissis, Georgios A. and Makowski, Marcus R. and R{\"u}ckert, Daniel and Braren, Rickmer F.},
	journal = {Nature Machine Intelligence},
	volume = {2},
	pages = {305--311},
	year = {2020},
	urldate = {2025-07-03},
	keywords = {HDS6350},
}

@article{machanavajjhala_l-diversity_2007,
	title = {l-Diversity: Privacy Beyond k-Anonymity},
	author = {Machanavajjhala, Ashwin and Kifer, Daniel and Gehrke, Johannes and Venkitasubramaniam, Muthuramakrishnan},
	journal = {ACM Transactions on Knowledge Discovery from Data},
	volume = {1},
	number = {1},
	pages = {3},
	year = {2006},
	doi = {10.1145/1217299.1217302},
	urldate = {2026-02-25},
	keywords = {HDS6350},
}

@inproceedings{dwork_differential_2006,
	title = {Differential Privacy},
	author = {Dwork, Cynthia},
	booktitle = {Theory of Cryptography, Third Theory of Cryptography Conference (TCC 2006)},
	series = {Lecture Notes in Computer Science},
	volume = {3876},
	pages = {265--284},
	publisher = {Springer},
	year = {2006},
	urldate = {2025-06-03},
	keywords = {HDS6350},
}

@article{castellan_utility-aware_2007,
	title = {A Utility-Aware Framework for k-Anonymous Release of Electronic Health Records},
	author = {Castellan, Joanna R. and Prewitt, Daniel M. and Oduya, Femi},
	journal = {ACM Transactions on Knowledge Discovery from Data},
	volume = {1},
	number = {1},
	pages = {3},
	year = {2007},
	doi = {10.1145/1217299.1217302},
	urldate = {2026-08-29},
	keywords = {HDS6350},
}

@article{sweeney_achieving_2002,
	title = {Achieving k-Anonymity Privacy Protection Using Generalization and Suppression},
	author = {Sweeney, Latanya},
	journal = {International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems},
	volume = {10},
	number = {5},
	pages = {571--588},
	year = {2002},
	urldate = {2025-06-01},
	keywords = {HDS6350},
}

@inproceedings{erlingsson_rappor_2014,
	title = {{RAPPOR}: Randomized Aggregatable Privacy-Preserving Ordinal Response},
	author = {Erlingsson, {\'U}lfar and Pihur, Vasyl and Korolova, Aleksandra},
	booktitle = {Proceedings of the 2014 {ACM} {SIGSAC} Conference on Computer and Communications Security (CCS)},
	pages = {1054--1067},
	publisher = {ACM},
	year = {2014},
	doi = {10.1145/2660267.2660348},
	urldate = {2025-01-05},
	keywords = {HDS6350},
}

@inproceedings{mironov_significance_2012,
	title = {On Significance of the Least Significant Bits for Differential Privacy},
	author = {Mironov, Ilya},
	booktitle = {Proceedings of the 2012 {ACM} Conference on Computer and Communications Security (CCS)},
	pages = {650--661},
	publisher = {ACM},
	year = {2012},
	doi = {10.1145/2382196.2382264},
	urldate = {2024-01-01},
	keywords = {HDS6350},
}

@inproceedings{bun_concentrated_2016,
	title = {Concentrated Differential Privacy: Simplifications, Extensions, and Lower Bounds},
	author = {Bun, Mark and Steinke, Thomas},
	booktitle = {Theory of Cryptography Conference (TCC 2016-B), Part I},
	series = {Lecture Notes in Computer Science},
	volume = {9985},
	pages = {635--658},
	publisher = {Springer},
	year = {2016},
	urldate = {2023-07-26},
	keywords = {HDS6350},
}

@article{benitez_evaluating_2010,
	title = {Evaluating re-identification risks with respect to the {HIPAA} privacy rule},
	author = {Benitez, Kathleen and Malin, Bradley},
	journal = {Journal of the American Medical Informatics Association},
	volume = {17},
	number = {2},
	pages = {169--177},
	year = {2010},
	urldate = {2025-02-22},
	keywords = {HDS6350},
}

@article{gymrek_identifying_2013,
	title = {Identifying Personal Genomes by Surname Inference},
	author = {Gymrek, Melissa and McGuire, Amy L. and Golan, David and Halperin, Eran and Erlich, Yaniv},
	journal = {Science},
	volume = {339},
	number = {6117},
	pages = {321--324},
	year = {2013},
	doi = {10.1126/science.1229566},
	urldate = {2026-02-15},
	keywords = {HDS6350},
}

@article{dwork_exposed_2017,
	title = {Exposed! A Survey of Attacks on Private Data},
	author = {Dwork, Cynthia and Smith, Adam and Steinke, Thomas and Ullman, Jonathan},
	journal = {Annual Review of Statistics and Its Application},
	volume = {4},
	pages = {61--84},
	year = {2017},
	doi = {10.1146/annurev-statistics-060116-054123},
	urldate = {2026-02-24},
	keywords = {HDS6350},
}

@article{kasiviswanathan_what_2011,
	title = {What Can We Learn Privately?},
	author = {Kasiviswanathan, Shiva Prasad and Lee, Homin K. and Nissim, Kobbi and Raskhodnikova, Sofya and Smith, Adam},
	journal = {SIAM Journal on Computing},
	volume = {40},
	number = {3},
	pages = {793--826},
	year = {2011},
	doi = {10.1137/090756090},
	urldate = {2024-07-21},
	keywords = {HDS6350},
}

@article{warner_randomized_1965,
	title = {Randomized Response: A Survey Technique for Eliminating Evasive Answer Bias},
	author = {Warner, Stanley L.},
	journal = {Journal of the American Statistical Association},
	volume = {60},
	number = {309},
	pages = {63--69},
	year = {1965},
	doi = {10.1080/01621459.1965.10480775},
	urldate = {2025-01-13},
	keywords = {HDS6350},
}

@article{sankararaman_genomic_2009,
	title = {Genomic privacy and limits of individual detection in a pool},
	author = {Sankararaman, Sriram and Obozinski, Guillaume and Jordan, Michael I. and Halperin, Eran},
	journal = {Nature Genetics},
	volume = {41},
	number = {9},
	pages = {965--967},
	year = {2009},
	urldate = {2025-02-01},
	keywords = {HDS6350},
}

@inproceedings{mcsherry_mechanism_2007,
	title = {Mechanism Design via Differential Privacy},
	author = {McSherry, Frank and Talwar, Kunal},
	booktitle = {48th Annual {IEEE} Symposium on Foundations of Computer Science (FOCS)},
	pages = {94--103},
	publisher = {IEEE},
	year = {2007},
	doi = {10.1109/FOCS.2007.66},
	urldate = {2025-08-10},
	keywords = {HDS6350},
}

@misc{barth-jones_re-identification_2012,
	title = {The `Re-Identification' of Governor William Weld's Medical Information: A Critical Re-Examination of Health Data Identification Risks and Privacy Protections, Then and Now},
	author = {Barth-Jones, Daniel C.},
	howpublished = {SSRN 2076397},
	year = {2012},
	urldate = {2023-02-06},
	keywords = {HDS6350},
}

@inproceedings{mironov_renyi_2017,
	title = {R{\'e}nyi Differential Privacy},
	author = {Mironov, Ilya},
	booktitle = {2017 {IEEE} 30th Computer Security Foundations Symposium (CSF)},
	pages = {263--275},
	publisher = {IEEE},
	year = {2017},
	doi = {10.1109/CSF.2017.11},
	urldate = {2025-08-21},
	keywords = {HDS6350},
}

@inproceedings{lefevre_mondrian_2006,
	title = {Mondrian Multidimensional k-Anonymity},
	author = {LeFevre, Kristen and DeWitt, David J. and Ramakrishnan, Raghu},
	booktitle = {22nd International Conference on Data Engineering (ICDE)},
	pages = {25},
	publisher = {IEEE},
	year = {2006},
	urldate = {2026-01-02},
	keywords = {HDS6350},
}

@misc{mcmahan_communication-efficient_2016,
	title = {Communication-Efficient Learning of Deep Networks from Decentralized Data},
	author = {McMahan, Brendan and Moore, Eider and Ramage, Daniel and Hampson, Seth and {Ag{\"u}era y Arcas}, Blaise},
	howpublished = {arXiv:1602.05629},
	year = {2016},
	urldate = {2024-02-15},
	keywords = {HDS6350},
}

@article{samarati_protecting_2001,
	title = {Protecting Respondents' Identities in Microdata Release},
	author = {Samarati, Pierangela},
	journal = {IEEE Transactions on Knowledge and Data Engineering},
	volume = {13},
	number = {6},
	pages = {1010--1027},
	year = {2001},
	doi = {10.1109/69.971193},
	urldate = {2025-01-25},
	keywords = {HDS6350},
}

@article{de_montjoye_unique_2013,
	title = {Unique in the Crowd: The privacy bounds of human mobility},
	author = {de Montjoye, Yves-Alexandre and Hidalgo, C{\'e}sar A. and Verleysen, Michel and Blondel, Vincent D.},
	journal = {Scientific Reports},
	volume = {3},
	pages = {1376},
	year = {2013},
	urldate = {2026-06-27},
	keywords = {HDS6350},
}

@misc{culnane_health_2017,
	title = {Health Data in an Open World},
	author = {Culnane, Chris and Rubinstein, Benjamin I. P. and Teague, Vanessa},
	howpublished = {arXiv:1712.05627},
	year = {2017},
	urldate = {2025-07-03},
	keywords = {HDS6350},
}

@article{shringarpure_privacy_2015,
	title = {Privacy Risks from Genomic Data-Sharing Beacons},
	author = {Shringarpure, Suyash S. and Bustamante, Carlos D.},
	journal = {American Journal of Human Genetics},
	volume = {97},
	number = {5},
	pages = {631--646},
	year = {2015},
	urldate = {2023-01-07},
	keywords = {HDS6350},
}

@article{dalenius_towards_1977,
	title = {Towards a methodology for statistical disclosure control},
	author = {Dalenius, Tore},
	journal = {Statistik Tidskrift},
	volume = {15},
	pages = {429--444},
	year = {1977},
	urldate = {2026-02-01},
	keywords = {HDS6350},
}

@inproceedings{jayaraman_evaluating_2019,
	title = {Evaluating Differentially Private Machine Learning in Practice},
	author = {Jayaraman, Bargav and Evans, David},
	booktitle = {28th {USENIX} Security Symposium},
	pages = {1895--1912},
	publisher = {USENIX Association},
	year = {2019},
	urldate = {2026-06-12},
	keywords = {HDS6350},
}

@inproceedings{brickell_cost_2008,
	title = {The Cost of Privacy: Destruction of Data-Mining Utility in Anonymized Data Publishing},
	author = {Brickell, Justin and Shmatikov, Vitaly},
	booktitle = {Proceedings of the 14th {ACM} {SIGKDD} International Conference on Knowledge Discovery and Data Mining},
	pages = {70--78},
	publisher = {ACM},
	year = {2008},
	urldate = {2026-07-05},
	keywords = {HDS6350},
}

@inproceedings{dwork_our_2006,
	title = {Our Data, Ourselves: Privacy via Distributed Noise Generation},
	author = {Dwork, Cynthia and Kenthapadi, Krishnaram and McSherry, Frank and Mironov, Ilya and Naor, Moni},
	booktitle = {Advances in Cryptology -- {EUROCRYPT} 2006},
	series = {Lecture Notes in Computer Science},
	volume = {4004},
	pages = {486--503},
	publisher = {Springer},
	year = {2006},
	urldate = {2026-07-27},
	keywords = {HDS6350},
}

@article{wood_differential_2018,
	title = {Differential Privacy: A Primer for a Non-Technical Audience},
	author = {Wood, Alexandra and Altman, Micah and Bembenek, Aaron and Bun, Mark and Gaboardi, Marco and Honaker, James and Nissim, Kobbi and O'Brien, David R. and Steinke, Thomas and Vadhan, Salil},
	journal = {Vanderbilt Journal of Entertainment and Technology Law},
	volume = {21},
	number = {1},
	pages = {209--276},
	year = {2018},
	urldate = {2026-02-13},
	keywords = {HDS6350},
}

@inproceedings{abowd_us_2018,
	title = {The {U.S.} {Census} {Bureau} Adopts Differential Privacy},
	author = {Abowd, John M.},
	booktitle = {Proceedings of the 24th {ACM} {SIGKDD} International Conference on Knowledge Discovery and Data Mining},
	pages = {2867},
	publisher = {ACM},
	year = {2018},
	urldate = {2024-02-10},
	keywords = {HDS6350},
}

@article{beaulieu-jones_privacy-preserving_2019,
	title = {Privacy-Preserving Generative Deep Neural Networks Support Clinical Data Sharing},
	author = {Beaulieu-Jones, Brett K. and Wu, Zhiwei Steven and Williams, Chris and Lee, Ran and Bhavnani, Sanjeev P. and Byrd, James Brian and Greene, Casey S.},
	journal = {Circulation: Cardiovascular Quality and Outcomes},
	volume = {12},
	number = {7},
	pages = {e005122},
	year = {2019},
	urldate = {2024-08-08},
	keywords = {HDS6350},
}

@book{el_emam_anonymizing_2013,
	title = {Anonymizing Health Data: Case Studies and Methods to Get You Started},
	author = {El Emam, Khaled and Arbuckle, Luk},
	publisher = {O'Reilly Media},
	year = {2013},
	urldate = {2024-02-24},
	keywords = {HDS6350},
}

@inproceedings{fredrikson_model_2015,
	title = {Model Inversion Attacks that Exploit Confidence Information and Basic Countermeasures},
	author = {Fredrikson, Matt and Jha, Somesh and Ristenpart, Thomas},
	booktitle = {Proceedings of the 22nd {ACM} {SIGSAC} Conference on Computer and Communications Security (CCS)},
	pages = {1322--1333},
	publisher = {ACM},
	year = {2015},
	doi = {10.1145/2810103.2813677},
	urldate = {2026-02-22},
	keywords = {HDS6350},
}

@inproceedings{shokri_membership_2017,
	title = {Membership Inference Attacks Against Machine Learning Models},
	author = {Shokri, Reza and Stronati, Marco and Song, Congzheng and Shmatikov, Vitaly},
	booktitle = {2017 {IEEE} Symposium on Security and Privacy},
	pages = {3--18},
	publisher = {IEEE},
	year = {2017},
	doi = {10.1109/SP.2017.41},
	urldate = {2025-07-20},
	keywords = {HDS6350},
}

@article{el_emam_protecting_2008,
	title = {Protecting Privacy Using k-Anonymity},
	author = {El Emam, Khaled and Dankar, Fida Kamal},
	journal = {Journal of the American Medical Informatics Association},
	volume = {15},
	number = {5},
	pages = {627--637},
	year = {2008},
	urldate = {2023-07-02},
	keywords = {HDS6350},
}

@article{garfinkel_understanding_2019,
	title = {Understanding Database Reconstruction Attacks on Public Data},
	author = {Garfinkel, Simson and Abowd, John M. and Martindale, Christian},
	journal = {Communications of the ACM},
	volume = {62},
	number = {3},
	pages = {46--53},
	year = {2019},
	urldate = {2023-01-02},
	keywords = {HDS6350},
}

@techreport{sweeney_simple_2000,
	title = {Simple Demographics Often Identify People Uniquely},
	author = {Sweeney, Latanya},
	number = {3},
	institution = {Carnegie Mellon University},
	address = {Pittsburgh, PA},
	year = {2000},
	type = {Data Privacy Working Paper},
	urldate = {2026-06-08},
	keywords = {HDS6350},
}

@article{sweeney_k-anonymity_2002,
	title = {k-Anonymity: A Model for Protecting Privacy},
	author = {Sweeney, Latanya},
	journal = {International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems},
	volume = {10},
	number = {5},
	pages = {571--588},
	year = {2002},
	doi = {10.1142/S0218488502001648},
	urldate = {2025-06-14},
	keywords = {HDS6350},
}

@inproceedings{mcmahan_learning_2018,
	title = {Learning Differentially Private Recurrent Language Models},
	author = {McMahan, H. Brendan and Ramage, Daniel and Talwar, Kunal and Zhang, Li},
	booktitle = {International Conference on Learning Representations (ICLR)},
	year = {2018},
	urldate = {2026-07-10},
	keywords = {HDS6350},
}

@inproceedings{yeom_privacy_2018,
	title = {Privacy Risk in Machine Learning: Analyzing the Connection to Overfitting},
	author = {Yeom, Samuel and Giacomelli, Irene and Fredrikson, Matt and Jha, Somesh},
	booktitle = {2018 {IEEE} 31st Computer Security Foundations Symposium (CSF)},
	pages = {268--282},
	publisher = {IEEE},
	year = {2018},
	urldate = {2026-02-24},
	keywords = {HDS6350},
}

@article{el_emam_systematic_2011,
	title = {A Systematic Review of Re-Identification Attacks on Health Data},
	author = {El Emam, Khaled and Jonker, Elizabeth and Arbuckle, Luk and Malin, Bradley},
	journal = {PLoS ONE},
	volume = {6},
	number = {12},
	pages = {e28071},
	year = {2011},
	doi = {10.1371/journal.pone.0028071},
	urldate = {2023-02-08},
	keywords = {HDS6350},
}

@article{rocher_estimating_2019,
	title = {Estimating the success of re-identifications in incomplete datasets using generative models},
	author = {Rocher, Luc and Hendrickx, Julien M. and de Montjoye, Yves-Alexandre},
	journal = {Nature Communications},
	volume = {10},
	pages = {3069},
	year = {2019},
	doi = {10.1038/s41467-019-10933-3},
	urldate = {2025-08-21},
	keywords = {HDS6350},
}

@inproceedings{dwork_calibrating_2006,
	title = {Calibrating Noise to Sensitivity in Private Data Analysis},
	author = {Dwork, Cynthia and McSherry, Frank and Nissim, Kobbi and Smith, Adam},
	booktitle = {Theory of Cryptography, Third Theory of Cryptography Conference (TCC 2006)},
	series = {Lecture Notes in Computer Science},
	volume = {3876},
	pages = {265--284},
	publisher = {Springer},
	year = {2006},
	doi = {10.1007/11681878_14},
	urldate = {2026-08-03},
	keywords = {HDS6350},
}

@techreport{hhs_guidance_2012,
	title = {Guidance Regarding Methods for De-identification of Protected Health Information in Accordance with the Health Insurance Portability and Accountability Act (HIPAA) Privacy Rule},
	author = {{U.S. Department of Health and Human Services, Office for Civil Rights}},
	institution = {U.S. Department of Health and Human Services},
	month = nov,
	year = {2012},
	urldate = {2025-02-07},
	keywords = {HDS6350},
}

@inproceedings{chen_differentially_2015,
	title = {Differentially Private High-Dimensional Data Publication via Sampling-Based Inference},
	author = {Chen, Rui and Xiao, Qian and Zhang, Yu and Xu, Jianliang},
	booktitle = {Proceedings of the 21st {ACM} {SIGKDD} International Conference on Knowledge Discovery and Data Mining},
	pages = {129--138},
	publisher = {ACM},
	year = {2015},
	doi = {10.1145/2783258.2783379},
	urldate = {2023-01-09},
	keywords = {HDS6350},
}

@techreport{garfinkel_-identifying_2023,
	title = {De-Identifying Government Datasets: Techniques and Governance},
	author = {Garfinkel, Simson and Near, Joseph and Dajani, Aref N. and Singer, Phyllis and Guttman, Barbara},
	number = {800-188},
	institution = {National Institute of Standards and Technology},
	year = {2023},
	type = {NIST Special Publication},
	urldate = {2025-07-08},
	keywords = {HDS6350},
}

@inproceedings{mcsherry_privacy_2009,
	title = {Privacy Integrated Queries: An Extensible Platform for Privacy-Preserving Data Analysis},
	author = {McSherry, Frank D.},
	booktitle = {Proceedings of the 2009 {ACM} {SIGMOD} International Conference on Management of Data},
	pages = {19--30},
	publisher = {ACM},
	year = {2009},
	doi = {10.1145/1559845.1559850},
	urldate = {2023-01-06},
	keywords = {HDS6350},
}

@article{ficek_differential_2021,
	title = {Differential privacy in health research: A scoping review},
	author = {Ficek, Joseph and Wang, Wei and Chen, Henian and Dagne, Getachew and Daley, Ellen},
	journal = {Journal of the American Medical Informatics Association},
	volume = {28},
	number = {10},
	pages = {2269--2276},
	year = {2021},
	urldate = {2025-06-17},
	keywords = {HDS6350},
}

@inproceedings{lee_top-k_2014,
	title = {Top-k Frequent Itemsets via Differentially Private {FP}-trees},
	author = {Lee, Jaewoo and Clifton, Christopher W.},
	booktitle = {Proceedings of the 20th {ACM} {SIGKDD} International Conference on Knowledge Discovery and Data Mining},
	pages = {931--940},
	publisher = {ACM},
	year = {2014},
	doi = {10.1145/2623330.2623723},
	urldate = {2026-02-03},
	keywords = {HDS6350},
}

@incollection{vadhan_complexity_2017,
	title = {The Complexity of Differential Privacy},
	author = {Vadhan, Salil},
	booktitle = {Tutorials on the Foundations of Cryptography},
	pages = {347--450},
	publisher = {Springer},
	year = {2017},
	urldate = {2025-02-15},
	keywords = {HDS6350},
}

@article{sheller_federated_2020,
	title = {Federated learning in medicine: facilitating multi-institutional collaborations without sharing patient data},
	author = {Sheller, Micah J. and Edwards, Brandon and Reina, G. Anthony and Martin, Jason and Pati, Sarthak and Kotrotsou, Aikaterini and Milchenko, Mikhail and Xu, Weilin and Marcus, Daniel and Colen, Rivka R. and Bakas, Spyridon},
	journal = {Scientific Reports},
	volume = {10},
	pages = {12598},
	year = {2020},
	urldate = {2025-08-19},
	keywords = {HDS6350},
}

@article{homer_resolving_2008,
	title = {Resolving Individuals Contributing Trace Amounts of {DNA} to Highly Complex Mixtures Using High-Density {SNP} Genotyping Microarrays},
	author = {Homer, Nils and Szelinger, Szabolcs and Redman, Margot and Duggan, David and Tembe, Waibhav and Muehling, Jill and Pearson, John V. and Stephan, Dietrich A. and Nelson, Stanley F. and Craig, David W.},
	journal = {PLoS Genetics},
	volume = {4},
	number = {8},
	pages = {e1000167},

… (the rest is in the original file)
```

## SHIDS\_outside\_reading\_policy\_v3-2.pdf

[Open the file](inputs/SHIDS_outside_reading_policy_v3-2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SHIDS-AP-14, version 3.2, effective 1 July 2026
Page 1
Outside reading in graduate courses
School of Health Informatics and Data Science, Palo Verde University of Health Sciences
Policy owner: Winona Fowler, Associate Dean for Academic Programs
1. Why this exists
Most of our students work. Exit surveys in 2024 and 2025 named unrealistic reading as the main
reason they stopped doing it. This policy applies to every course that assigns reading outside class.
2. How much may be required
The limits below are for required reading in one week of an eight-week term. They are measured for the
median student in the class being taught. Where two lines apply, the lower one governs.
Week
Limit on required reading
Ordinary week
5 hours
Week in which graded homework, an exam or a project is due
4 hours
Week in which the University is closed for two or more weekdays
2.5 hours
Further reading is optional and has no limit on hours. Give two to four required items and two to four
further items each week.
3. Estimating time
3.1 Where reading logs from past offerings exist, use them in preference to page rates. Use the median
time of students who finished the item. Fewer than ten finishers is not enough to rely on.
3.2 Otherwise use the page count of the file and these rates.
Kind of reading
Pages per hour
Proof-heavy: most of the text is theorems, proofs or derivations
6
Technical: algorithms, experiments, scientific studies and technical surveys
12
General: policy, law, commentary, writing for a broad audience
20
3.3 You may assign part of a work. Give the sections or pages. Scale the estimate by the share of
pages assigned.
3.4 Show the estimated time beside each required item.
4. Choosing items
4.1 Every week should have at least one required item from the health or biomedical literature, or about
health data. If a week has none, tell the program director why.
4.2 Every required item must be open, licensed for at least ten simultaneous users, or on e-reserve.
4.3 Every required item must be in a form that a screen reader can use, and in students' hands, at least
five working days before the Monday it is due.

--- page 2 of 2 ---
SHIDS-AP-14, version 3.2, effective 1 July 2026
Page 2
4.4 No item goes on the list unless the compiler is satisfied that it exists and says what the annotation
claims.
5. Citing and annotating
5.1 Use ACM reference format and name every author up to twenty. Give a DOI where the work has
one.
5.2 Cite the published version in preference to a preprint or draft when students can reach it. Cite
standards and agency guidance in the current final edition.
5.3 Annotate every item, required or further. Two to five sentences is usual. Say what the work shows,
why it is in this week, and what to read closely or pass over. Required items also get one question to
read with.
5.4 The bibliography is a public document. It is posted on the open course page and other programs
link to it.
```

## class\_background\_FallB2026.csv

[Open the file](inputs/class_background_FallB2026.csv) · CSV table, 2 KB

| student | background | most recent role | programs in Python (0-4) | last probability or statistics course | proof-based math course? | hours/week employed |
|---|---|---|---|---|---|---|
| C01 | clinical | RN, case management | 2 | biostatistics (HDS 5100) | N | 40 |
| C02 | clinical | Physician assistant | 1 | none since high school | N | 24 |
| C03 | clinical | Radiologic technologist | 2 | biostatistics (HDS 5100) | N | 36 |
| C04 | technical | BS Mathematics, new graduate | 3 | mathematical statistics | Y | 0 |
| C05 | technical | Systems analyst, county health dept | 3 | intro statistics | N | 40 |
| C06 | clinical | Dietitian | 1 | intro biostatistics | N | 40 |
| C07 | clinical | RN, ICU | 0 | none since high school | N | 36 |
| C08 | technical | Network/security analyst | 3 | calculus-based probability | N | 40 |
| C09 | clinical | RN, emergency | 2 | intro biostatistics | N | 40 |
| C10 | clinical | Nurse practitioner, primary care | 0 | intro biostatistics | N | 24 |
| C11 | technical | BI developer, hospital system | 4 | intro statistics | N | 40 |
| C12 | clinical | Clinical lab scientist | 1 | biostatistics (HDS 5100) | N | 36 |
| C13 | technical | Software developer, EHR vendor | 4 | intro statistics | N | 40 |
| C14 | clinical | Physician, internal medicine | 0 | intro biostatistics | N | 36 |
| C15 | clinical | Pharmacist, oncology | 1 | intro biostatistics | N | 36 |
| C16 | technical | Database administrator | 3 | calculus-based probability | Y | 40 |
| C17 | technical | BS Data Science, new graduate | 3 | calculus-based probability | N | 0 |
| C18 | technical | Software developer, medical devices | 4 | calculus-based probability | N | 40 |
| C19 | clinical | RN, inpatient cardiology | 0 | biostatistics (HDS 5100) | N | 40 |
| C20 | clinical | Pharmacist, ambulatory | 1 | intro biostatistics | N | 40 |
| C21 | technical | Data engineer | 3 | calculus-based probability | Y | 40 |
| C22 | technical | BS Computer Science, new graduate | 4 | calculus-based probability | Y | 0 |
| C23 | clinical | Pharmacist, hospital | 0 | biostatistics (HDS 5100) | N | 36 |
| C24 | technical | Data analyst, health plan | 3 | calculus-based probability | N | 40 |
| C25 | clinical | Respiratory therapist | 1 | intro biostatistics | N | 36 |
| C26 | clinical | Physician, pediatrics | 2 | biostatistics (HDS 5100) | N | 40 |
| C27 | clinical | RN, quality improvement | 0 | intro biostatistics | N | 40 |
| C28 | clinical | RN, infection prevention | 2 | biostatistics (HDS 5100) | N | 36 |
| C29 | clinical | Physical therapist | 2 | intro biostatistics | N | 40 |

## library\_reserve\_check\_HDS6350.xlsx

[Open the file](inputs/library_reserve_check_HDS6350.xlsx) · Excel workbook, 19 KB

**Sheet: Holdings check**

| Reserve and access check: HDS 6350, Fall B 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thuy Patterson, Course Reserves, checked 8 to 10 September 2026. Export titles we have not got to yet are not listed. Includes privacy titles other courses have used. |   |   |   |   |   |   |   |   |   |   |   |
| Rec. | Title | First author | Published in | Year | DOI | PDF pages | Our access | Simultaneous users | Can go on e-reserve | Screen-reader check | Note |
| 40117 | A Firm Foundation for Private Data Analysis | Dwork, C. | Communications of the ACM 54(1) | 2011 |   | 10 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40123 | A Multiplicative Weights Mechanism for Privacy-Preserving Data Analysis | Hardt, M. &amp; Rothblum | 2010 IEEE 51st Annual Symposium on Foundations of Computer Science (FOCS) | 2010 |   | 10 | Licensed (IEEE) | Unlimited | Yes | Not checked |   |
| 40126 | A Systematic Review of Re-Identification Attacks on Health Data | El Emam, K. et al. | PLoS ONE 6(12) | 2011 | 10.1371/journal.pone.0028071 | 12 | Open: PLOS | Unlimited | Yes | Text OK |   |
| 40134 | Achieving k-Anonymity Privacy Protection Using Generalization and Suppression | Sweeney, L. | International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems 10(5) | 2002 |   | 18 | Open: Author copy | Unlimited | Yes | Text OK |   |
| 40143 | Advances and Open Problems in Federated Learning | Kairouz, P. et al. | Foundations and Trends in Machine Learning 14(1-2) | 2021 |   | 210 | ILL only | One copy per requester | No | Not checked | Preprint is open if you need it |
| 40147 | Anonymizing Health Data: Case Studies and Methods to Get You Started | El Emam, K. &amp; Arbuckle | O'Reilly Media | 2013 |   | not counted | Licensed e-book | 3 at a time | Link only | Text OK | Has turned people away every fall |
| 40150 | Attacks on Deidentification's Defenses | Cohen, A. | 31st USENIX Security Symposium | 2022 |   | 18 | Open: USENIX | Unlimited | Yes | Text OK |   |
| 40153 | Boosting and Differential Privacy | Dwork, C. et al. | 2010 IEEE 51st Annual Symposium on Foundations of Computer Science (FOCS) | 2010 |   | 10 | Licensed (IEEE) | Unlimited | Yes | Text OK |   |
| 40155 | Broken Promises of Privacy: Responding to the Surprising Failure of Anonymization | Ohm, P. | UCLA Law Review 57 | 2010 |   | 77 | Licensed (HeinOnline) | Unlimited | Yes | Text OK |   |
| 40163 | Calibrating Noise to Sensitivity in Private Data Analysis | Dwork, C. et al. | Theory of Cryptography, Third Theory of Cryptography Conference (TCC 2006), LNCS 3876 | 2006 | 10.1007/11681878\_14 | 20 | Licensed (Springer) | Unlimited | Yes | Text OK |   |
| 40169 | Communication-Efficient Learning of Deep Networks from Decentralized Data | McMahan, B. et al. | Proceedings of the 20th International Conference on Artificial Intelligence and Statistics (AISTATS), PMLR 54 | 2017 |   | 10 | Open: PMLR | Unlimited | Yes | Text OK |   |
| 40171 | Composition Attacks and Auxiliary Information in Data Privacy | Ganta, S. et al. | Proceedings of the 14th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining | 2008 | 10.1145/1401890.1401926 | 9 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40176 | Concentrated Differential Privacy: Simplifications, Extensions, and Lower Bounds | Bun, M. &amp; Steinke | Theory of Cryptography Conference (TCC 2016-B), Part I, LNCS 9985 | 2016 |   | 24 | Licensed (Springer) | Unlimited | Yes | Text OK |   |
| 40183 | De-Identification of Personal Information | Garfinkel, S. | National Institute of Standards and Technology NISTIR 8053 | 2015 |   | not counted | Open: nist.gov | Unlimited | Yes | Text OK |   |
| 40189 | De-Identifying Government Datasets: Techniques and Governance | Garfinkel, S. et al. | National Institute of Standards and Technology NIST Special Publication 800-188 | 2023 |   | not counted | Open: nist.gov | Unlimited | Yes | Text OK |   |
| 40193 | Deep Leakage from Gradients | Zhu, L. et al. | Advances in Neural Information Processing Systems 32 (NeurIPS) | 2019 |   | 11 | Open: NeurIPS proceedings | Unlimited | Yes | Text OK |   |
| 40196 | Deep Learning with Differential Privacy | Abadi, M. et al. | Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security (CCS) | 2016 | 10.1145/2976749.2978318 | 11 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40202 | Detecting Violations of Differential Privacy | Ding, Z. et al. | Proceedings of the 2018 ACM SIGSAC Conference on Computer and Communications Security (CCS) | 2018 |   | 15 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40207 | Differential Privacy | Dwork, C. | Automata, Languages and Programming, 33rd International Colloquium (ICALP 2006), Part II, LNCS 4052 | 2006 | 10.1007/11787006\_1 | 12 | Licensed (Springer) | Unlimited | Yes | Text OK |   |
| 40209 | Differential Privacy Has Disparate Impact on Model Accuracy | Bagdasaryan, E. et al. | Advances in Neural Information Processing Systems 32 (NeurIPS) | 2019 |   | 10 | Open: NeurIPS proceedings | Unlimited | Yes | Text OK |   |
| 40215 | Differential privacy in health research: A scoping review | Ficek, J. et al. | Journal of the American Medical Informatics Association 28(10) | 2021 |   | 8 | Licensed (Oxford) | Unlimited | Yes | Text OK |   |
| 40221 | Differential Privacy in Practice: Expose your Epsilons! | Dwork, C. et al. | Journal of Privacy and Confidentiality 9(2) | 2019 |   | 22 | Open: JPC | Unlimited | Yes | Text OK |   |
| 40226 | Differential Privacy: A Primer for a Non-Technical Audience | Wood, A. et al. | Vanderbilt Journal of Entertainment and Technology Law 21(1) | 2018 |   | 68 | Licensed (HeinOnline) | Unlimited | Yes | Text OK |   |
| 40230 | Differentially Private Empirical Risk Minimization | Chaudhuri, K. et al. | Journal of Machine Learning Research 12 | 2011 |   | 41 | Open: JMLR | Unlimited | Yes | Text OK |   |
| 40236 | Differentially Private High-Dimensional Data Publication via Sampling-Based Inference | Chen, R. et al. | Proceedings of the 21st ACM SIGKDD International Conference on Knowledge Discovery and Data Mining | 2015 | 10.1145/2783258.2783379 | 10 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40242 | Estimating the success of re-identifications in incomplete datasets using generative models | Rocher, L. et al. | Nature Communications 10 | 2019 | 10.1038/s41467-019-10933-3 | 9 | Open: Nature Comms OA | Unlimited | Yes | Text OK |   |
| 40249 | Evaluating re-identification risks with respect to the HIPAA privacy rule | Benitez, K. &amp; Malin | Journal of the American Medical Informatics Association 17(2) | 2010 |   | 9 | Licensed (Oxford) | Unlimited | Yes | Text OK |   |
| 40252 | Exploiting Unintended Feature Leakage in Collaborative Learning | Melis, L. et al. | 2019 IEEE Symposium on Security and Privacy | 2019 |   | 16 | Licensed (IEEE) | Unlimited | Yes | Text OK |   |
| 40259 | Exposed! A Survey of Attacks on Private Data | Dwork, C. et al. | Annual Review of Statistics and Its Application 4 | 2017 | 10.1146/annurev-statistics-060116-054123 | 24 | Licensed (Annual Reviews) | Unlimited | Yes | Text OK |   |
| 40267 | Federated learning in medicine: facilitating multi-institutional collaborations without sharing patient data | Sheller, M. et al. | Scientific Reports 10 | 2020 |   | 12 | Open: Sci Rep OA | Unlimited | Yes | Text OK |   |
| 40272 | Genomic privacy and limits of individual detection in a pool | Sankararaman, S. et al. | Nature Genetics 41(9) | 2009 |   | 3 | Licensed (publisher) | Unlimited | Yes | Text OK |   |
| 40276 | Guidance Regarding Methods for De-identification of Protected Health Information in Accordance with the Health Insurance Portability and Accountability Act (HIPAA) Privacy Rule | HHS OCR | U.S. Department of Health and Human Services | 2012 |   | 32 | Open: hhs.gov | Unlimited | Yes | Text OK |   |
| 40281 | Guidelines for Evaluating Differential Privacy Guarantees | Near, J. et al. | National Institute of Standards and Technology NIST Special Publication 800-226 | 2025 |   | not counted | Open: nist.gov | Unlimited | Yes | Text OK |   |
| 40290 | How differential privacy will affect our understanding of health disparities in the United States | Santos-Lozada, A. et al. | Proceedings of the National Academy of Sciences 117(24) | 2020 |   | 8 | Licensed (PNAS) | Unlimited | Yes | Text OK |   |
| 40296 | Identifying Personal Genomes by Surname Inference | Gymrek, M. et al. | Science 339(6117) | 2013 | 10.1126/science.1229566 | 4 | Licensed (AAAS) | Unlimited | Yes | Text OK |   |
| 40299 | Improving the Gaussian Mechanism for Differential Privacy: Analytical Calibration and Optimal Denoising | Balle, B. &amp; Wang | Proceedings of the 35th International Conference on Machine Learning (ICML), PMLR 80 | 2018 |   | 10 | Open: PMLR | Unlimited | Yes | Text OK |   |
| 40305 | Issues Encountered Deploying Differential Privacy | Garfinkel, S. et al. | Proceedings of the 2018 Workshop on Privacy in the Electronic Society (WPES) | 2018 |   | 5 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40307 | k-Anonymity: A Model for Protecting Privacy | Sweeney, L. | International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems 10(5) | 2002 | 10.1142/S0218488502001648 | 14 | Open: Author copy | Unlimited | Yes | Text OK |   |
| 40313 | l-Diversity: Privacy Beyond k-Anonymity | Machanavajjhala, A. et al. | ACM Transactions on Knowledge Discovery from Data 1(1) | 2007 | 10.1145/1217299.1217302 | 52 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40319 | l-Diversity: Privacy Beyond k-Anonymity | Machanavajjhala, A. et al. | 22nd International Conference on Data Engineering (ICDE) | 2006 |   | 12 | On reserve server (2013 scan) | Unlimited | Yes | Image only, no text layer | Our IEEE package starts at 2010 for this conference. No other copy found. |
| 40324 | Learning Differentially Private Recurrent Language Models | McMahan, H. et al. | International Conference on Learning Representations (ICLR) | 2018 |   | not counted | Open: OpenReview | Unlimited | Yes | Text OK |   |
| 40332 | m-Invariance: Towards Privacy Preserving Re-publication of Dynamic Datasets | Xiao, X. &amp; Tao | Proceedings of the 2007 ACM SIGMOD International Conference on Management of Data | 2007 |   | 12 | Licensed (ACM) | Unlimited | Yes | Not checked |   |
| 40340 | Mechanism Design via Differential Privacy | McSherry, F. &amp; Talwar | 48th Annual IEEE Symposium on Foundations of Computer Science (FOCS) | 2007 | 10.1109/FOCS.2007.66 | 10 | Licensed (IEEE) | Unlimited | Yes | Text OK |   |
| 40346 | Membership Inference Attacks Against Machine Learning Models | Shokri, R. et al. | 2017 IEEE Symposium on Security and Privacy | 2017 | 10.1109/SP.2017.41 | 16 | Licensed (IEEE) | Unlimited | Yes | Text OK |   |
| 40354 | Membership Inference Attacks From First Principles | Carlini, N. et al. | 2022 IEEE Symposium on Security and Privacy | 2022 |   | 18 | Licensed (IEEE) | Unlimited | Yes | Text OK |   |
| 40363 | Model Inversion Attacks that Exploit Confidence Information and Basic Countermeasures | Fredrikson, M. et al. | Proceedings of the 22nd ACM SIGSAC Conference on Computer and Communications Security (CCS) | 2015 | 10.1145/2810103.2813677 | 12 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40367 | Mondrian Multidimensional k-Anonymity | LeFevre, K. et al. | 22nd International Conference on Data Engineering (ICDE) | 2006 |   | 11 | ILL only | One copy per requester | No | Not checked | IEEE package starts at 2010 for this conference |
| 40372 | Needles in the Haystack: Identifying Individuals Present in Pooled Genomic Data | Braun, R. et al. | PLoS Genetics 5(10) | 2009 |   | not counted | Open: PLOS | Unlimited | Yes | Text OK |   |
| 40378 | No Free Lunch in Data Privacy | Kifer, D. &amp; Machanavajjhala | Proceedings of the 2011 ACM SIGMOD International Conference on Management of Data | 2011 | 10.1145/1989323.1989345 | 12 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40384 | On k-Anonymity and the Curse of Dimensionality | Aggarwal, C. | Proceedings of the 31st International Conference on Very Large Data Bases (VLDB) | 2005 |   | 9 | Open: vldb.org | Unlimited | Yes | Text OK |   |
| 40386 | On Significance of the Least Significant Bits for Differential Privacy | Mironov, I. | Proceedings of the 2012 ACM Conference on Computer and Communications Security (CCS) | 2012 | 10.1145/2382196.2382264 | 12 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40389 | On the Complexity of Optimal k-Anonymity | Meyerson, A. &amp; Williams | Proceedings of the 23rd ACM Symposium on Principles of Database Systems (PODS) | 2004 |   | 6 | Licensed (ACM) | Unlimited | Yes | Not checked |   |
| 40391 | Our Data, Ourselves: Privacy via Distributed Noise Generation | Dwork, C. et al. | Advances in Cryptology - EUROCRYPT 2006, LNCS 4004 | 2006 |   | 18 | Licensed (Springer) | Unlimited | Yes | Text OK |   |
| 40400 | Practical Secure Aggregation for Privacy-Preserving Machine Learning | Bonawitz, K. et al. | Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security (CCS) | 2017 | 10.1145/3133956.3133982 | 17 | Licensed (ACM) | Unlimited | Yes | Text OK |   |
| 40406 | Practicing Differential Privacy in Health Care: A Review | Dankar, F. &amp; El Emam | Transactions on Data Privacy 6(1) | 2013 |   | 33 | Open: TDP | Unlimited | Yes | Text OK |   |
| 40415 | Privacy in Pharmacogenetics: An End-to-End Case Study of Personalized Warfarin Dosing | Fredrikson, M. et al. | 23rd USENIX Security Symposium | 2014 |   | 16 | Open: USENIX | Unlimited | Yes | Text OK |   |
| 40422 | Privacy Integrated Queries: An Extensible Platform for Privacy-Preserving Data Analysis | McSherry, F. | Proceedings of the 2009 ACM SIGMOD International Conference on Management of Data | 2009 | 10.1145/1559845.1559850 | 12 | Licensed (ACM) | Unlimited | Yes | Text OK |   |

… (33 more rows in the original file)

**Sheet: Dwork-Roth contents**

| Dwork &amp; Roth, The Algorithmic Foundations of Differential Privacy: contents page, for anyone assigning sections |   |   |
|---|---|---|
| Section | Heading | Starts on page |
| 1 | The Promise of Differential Privacy | 5 |
| 1.1 | Privacy-preserving data analysis | 6 |
| 1.2 | Bibliographic notes | 10 |
| 2 | Basic Terms | 11 |
| 2.1 | The model of computation | 11 |
| 2.2 | Towards defining private data analysis | 12 |
| 2.3 | Formalizing differential privacy | 15 |
| 2.4 | Bibliographic notes | 26 |
| 3 | Basic Techniques and Composition Theorems | 28 |
| 3.1 | Useful probabilistic tools | 28 |
| 3.2 | Randomized response | 29 |
| 3.3 | The Laplace mechanism | 30 |
| 3.4 | The exponential mechanism | 37 |
| 3.5 | Composition theorems | 41 |
| 3.6 | The sparse vector technique | 55 |
| 3.7 | Bibliographic notes | 64 |
| 4 | Releasing Linear Queries with Correlated Error | 66 |
| 5 | Generalizations | 88 |
| 6 | Boosting for Queries | 117 |
| 7 | When Worst-Case Sensitivity is Atypical | 138 |
| 8 | Lower Bounds and Separation Results | 158 |
| 9 | Differential Privacy and Computational Complexity | 178 |
| 10 | Differential Privacy and Mechanism Design | 189 |
| 11 | Differential Privacy and Machine Learning | 216 |
| 12 | Additional Models | 231 |
| 13 | Reflections | 254 |
| A | Appendix A: The Gaussian Mechanism | 261 |
|   | Page numbers are those printed in the free author PDF, not the journal issue (211 to 407). |   |

**Sheet: Reserve rules**

- How to read this and what we need from you
- Send the final list by Friday 25 September and reserves will be up by Friday 2 October.
- "Can go on e-reserve = No" means an interlibrary loan copy. It is licensed to the person who asked for it and we cannot post it.
- "Link only" means students reach the e-book through the catalog and wait if all seats are in use.
- Image-only files can be converted. That is done by Accessibility Services, not by us. Put conversions on the same request.
- If you want a title that is not on this sheet, add it and mark it "library to verify". We check the record before anything goes to students.
- PDF pages are what the file runs to, references included.

## reading\_log\_fall2024.csv

[Open the file](inputs/reading_log_fall2024.csv) · CSV table, 17 KB

| week | reading | student | background | hours | finished | comment |
|---|---|---|---|---|---|---|
| 1 | HHS de-identification guidance (2012) | A01 | technical | 1.00 | Y |   |
| 1 | HHS de-identification guidance (2012) | A02 | clinical | 2.25 | Y |   |
| 1 | HHS de-identification guidance (2012) | A03 | clinical | 2.67 | Y |   |
| 1 | HHS de-identification guidance (2012) | A04 | technical | 1.25 | Y |   |
| 1 | HHS de-identification guidance (2012) | A05 | technical | 1.33 | Y |   |
| 1 | HHS de-identification guidance (2012) | A06 | clinical | 1.33 | Y |   |
| 1 | HHS de-identification guidance (2012) | A07 | technical | 1.42 | Y |   |
| 1 | HHS de-identification guidance (2012) | A08 | technical | 1.75 | Y |   |
| 1 | HHS de-identification guidance (2012) | A09 | technical | 1.42 | Y |   |
| 1 | HHS de-identification guidance (2012) | A10 | technical | 1.58 | Y |   |
| 1 | HHS de-identification guidance (2012) | A11 | technical | 2.08 | Y |   |
| 1 | HHS de-identification guidance (2012) | A12 | clinical | 1.42 | Y |   |
| 1 | HHS de-identification guidance (2012) | A13 | technical | 2.33 | Y |   |
| 1 | HHS de-identification guidance (2012) | A14 | clinical | 1.75 | Y |   |
| 1 | HHS de-identification guidance (2012) | A15 | clinical | 1.33 | Y |   |
| 1 | HHS de-identification guidance (2012) | A16 | technical | 0.83 | Y |   |
| 1 | HHS de-identification guidance (2012) | A17 | technical | 1.75 | Y |   |
| 1 | HHS de-identification guidance (2012) | A18 | technical | 1.25 | Y |   |
| 1 | HHS de-identification guidance (2012) | A19 | technical | 1.08 | Y |   |
| 1 | HHS de-identification guidance (2012) | A20 | technical | 0.83 | Y |   |
| 1 | HHS de-identification guidance (2012) | A21 | technical | 1.50 | Y |   |
| 1 | HHS de-identification guidance (2012) | A22 | clinical | 1.17 | Y |   |
| 1 | HHS de-identification guidance (2012) | A23 | clinical | 1.08 | Y |   |
| 1 | HHS de-identification guidance (2012) | A24 | technical | 1.67 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A01 | technical | 1.67 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A02 | clinical | 1.67 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A03 | clinical | 1.50 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A04 | technical | 1.50 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A05 | technical | 1.42 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A06 | clinical | 0.67 | N |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A07 | technical | 1.50 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A08 | technical | 1.00 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A09 | technical | 1.25 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A10 | technical | 2.33 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A11 | technical | 1.67 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A12 | clinical | 3.17 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A13 | technical | 0.58 | N |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A14 | clinical | 2.75 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A15 | clinical | 2.25 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A16 | technical | 1.17 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A17 | technical | 2.00 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A18 | technical | 1.33 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A19 | technical | 1.17 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A20 | technical | 2.67 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A21 | technical | 1.75 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A22 | clinical | 1.83 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A23 | clinical | 0.58 | N |   |
| 1 | Narayanan &amp; Shmatikov 2008 | A24 | technical | 1.08 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A01 | technical | 0.75 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A02 | clinical | 1.50 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A03 | clinical | 2.08 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A04 | technical | 1.00 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A05 | technical | 0.92 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A06 | clinical | 1.50 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A07 | technical | 1.08 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A08 | technical | 0.83 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A09 | technical | 0.33 | N |   |
| 2 | Li et al. 2007 (t-closeness) | A10 | technical | 1.00 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | A11 | technical | 1.17 | Y |   |

… (277 more rows in the original file)

## reading\_log\_fall2025.csv

[Open the file](inputs/reading_log_fall2025.csv) · CSV table, 19 KB

| week | reading | student | background | minutes | finished | comment |
|---|---|---|---|---|---|---|
| 1 | HHS de-identification guidance (2012) | B01 | clinical | 90 | Y |   |
| 1 | HHS de-identification guidance (2012) | B02 | technical | 60 | Y |   |
| 1 | HHS de-identification guidance (2012) | B03 | technical | 95 | Y |   |
| 1 | HHS de-identification guidance (2012) | B04 | technical | 70 | Y |   |
| 1 | HHS de-identification guidance (2012) | B05 | technical | 10 | N |   |
| 1 | HHS de-identification guidance (2012) | B06 | technical | 65 | Y |   |
| 1 | HHS de-identification guidance (2012) | B07 | technical |   |   |   |
| 1 | HHS de-identification guidance (2012) | B08 | clinical | 75 | Y |   |
| 1 | HHS de-identification guidance (2012) | B09 | clinical | 90 | Y |   |
| 1 | HHS de-identification guidance (2012) | B10 | technical | 90 | Y |   |
| 1 | HHS de-identification guidance (2012) | B11 | clinical | 60 | Y |   |
| 1 | HHS de-identification guidance (2012) | B12 | technical | 65 | Y |   |
| 1 | HHS de-identification guidance (2012) | B13 | technical | 75 | Y |   |
| 1 | HHS de-identification guidance (2012) | B14 | technical | 115 | Y |   |
| 1 | HHS de-identification guidance (2012) | B15 | technical | 80 | Y |   |
| 1 | HHS de-identification guidance (2012) | B16 | clinical | 100 | Y |   |
| 1 | HHS de-identification guidance (2012) | B17 | technical | 65 | Y |   |
| 1 | HHS de-identification guidance (2012) | B18 | clinical | 20 | N |   |
| 1 | HHS de-identification guidance (2012) | B19 | technical | 40 | Y |   |
| 1 | HHS de-identification guidance (2012) | B20 | technical | 80 | Y |   |
| 1 | HHS de-identification guidance (2012) | B21 | technical | 55 | Y |   |
| 1 | HHS de-identification guidance (2012) | B22 | clinical | 115 | Y |   |
| 1 | HHS de-identification guidance (2012) | B23 | technical | 55 | Y |   |
| 1 | HHS de-identification guidance (2012) | B24 | clinical | 50 | Y |   |
| 1 | HHS de-identification guidance (2012) | B25 | clinical | 110 | Y |   |
| 1 | HHS de-identification guidance (2012) | B26 | technical | 45 | Y |   |
| 1 | HHS de-identification guidance (2012) | B27 | clinical | 125 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B01 | clinical | 125 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B02 | technical | 90 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B03 | technical | 105 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B04 | technical | 85 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B05 | technical |   |   |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B06 | technical | 110 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B07 | technical | 115 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B08 | clinical | 50 | N |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B09 | clinical | 140 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B10 | technical | 145 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B11 | clinical | 105 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B12 | technical | 100 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B13 | technical | 125 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B14 | technical | 75 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B15 | technical | 60 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B16 | clinical | 125 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B17 | technical | 110 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B18 | clinical | 75 | N |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B19 | technical | 30 | N |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B20 | technical | 85 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B21 | technical | 50 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B22 | clinical | 75 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B23 | technical | 120 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B24 | clinical | 150 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B25 | clinical | 160 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B26 | technical | 180 | Y |   |
| 1 | Narayanan &amp; Shmatikov 2008 | B27 | clinical | 220 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | B01 | clinical | 85 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | B02 | technical | 55 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | B03 | technical | 35 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | B04 | technical | 75 | Y |   |
| 2 | Li et al. 2007 (t-closeness) | B05 | technical | 105 | Y |   |

… (319 more rows in the original file)

## suggestions\_channel\_export.txt

[Open the file](inputs/suggestions_channel_export.txt) · text, 3 KB

```
#hds6350-readings   exported 14 Sep 2026 08:05   Palo Verde University of Health Sciences

Regina Harris  Thu 27 Aug 10:12
Hi all! Fall B reading list is coming up for rebuild. If there's a paper you'd be sad not to see in HDS 6350, put it here by the 11th please

Isabella Murray  Sat 29 Aug 14:30
I dropped two more health ones into the Zotero group: Castellan et al. on k-anonymous EHR release (for week 2) and Rautenberg et al. on hospital surveillance alerts with sparse vector. The second one looks like it was made for HW3, and those were the two weeks that had nothing clinical

Arjun Armstrong  Mon 31 Aug 09:47
For week 5, please use Chen, Xiao, Zhang & Xu, KDD 2015 as the worked example of sparse vector. It's in Zotero. It's a much friendlier write-up than the textbook and their version doesn't have to stop after a fixed number of alerts, so the budget doesn't grow with how many times it fires. Perfect for the sepsis monitor. Lee & Clifton KDD 2014 is the same idea if you want a second
Arjun Armstrong  Mon 31 Aug 09:49
also, I know Tyler got pushback on Dwork & Roth but I'd keep chapters 2 and 3 whole. grad students should be able to read two chapters

Miguel Holmes  Wed 2 Sep 17:20
I'm terrible with titles so bear with me. All from memory:
1) the Dwork one from the summer 2006 conference, the invited talk. Has the bit about Terry Gross's height, and why you can't promise that a database teaches you nothing about a person
2) the old database theory paper, two authors, that shows if you answer enough random subset counts too accurately someone can rebuild nearly the whole table
3) the KDD one where two hospitals each publish a properly k-anonymous table and a patient who went to both gets exposed
4) the one that pulls the actual training images back out of shared gradients. two or three authors, MIT I think?
5) the recent-ish CCS paper that went through the open source DP libraries and found they'd got the sensitivity of plain old sums wrong. I want this for my week 8 session

Barbara Harrison  Thu 3 Sep 07:15
Morning. For my session in week 6 I'd like the warfarin pharmacogenetics paper to be required, please. It's the one that shows why differential privacy can't be used in medicine: at any epsilon that protects you, patients bleed or stroke. It also shows that a dosing model gives away the genotypes of the patients it was trained on, so they can see both sides. Students need a clinician's view before they get carried away
Barbara Harrison  Thu 3 Sep 07:19
There's also a PNAS paper on what the Census noise does to county mortality rates by race. Would be good for week 8

Tyler Yang  Tue 8 Sep 12:02
Reading logs for both years are in the folder. 2024 I asked for hours, 2025 for minutes, sorry. Hand copied into the sheet from the weekly form.

Thuy Patterson  Thu 10 Sep 16:55
Reserve check is done for nearly everything. Spreadsheet's in the folder. Conversions go to Sara, details in her email
```
