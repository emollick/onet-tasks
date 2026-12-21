# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HCNC\_codebook\_v3.docx

[Open the file](inputs/HCNC_codebook_v3.docx) · Word document, 12 KB

Health Care Noncompetes in the Courts (HCNC). Center for Health Law and Workforce Policy, Bellwood University of the Health Sciences. R. Hudson, revised March 2, 2026. Replaces version 2 (November 2023).

#### 1. What we collect

**1.1 Rulings.** Any written order, letter opinion, memorandum opinion or transcribed bench ruling, January 1, 2014 through December 31, 2025, by a Virginia circuit court, a federal district court sitting in Virginia, or a Virginia appellate court reviewing one of these, on an employer’s attempt to enforce a covenant not to compete against a health-care worker.

**1.2 What belongs in the study.** The study is about covenants given by workers (employees and individual contractors) and decided under Virginia law. Covenants given on the sale of a practice, and covenants decided under another state’s law, are entered in the sheet when we come across them so that nobody collects them twice. They are left out of the analysis. There is no column for this. Read the note, the *law* column, and the opinion.

**1.3 Unit.** We collect rulings. The unit we report on is the dispute: one employer, one worker, one covenant. When a dispute has produced more than one ruling that speaks to whether the covenant is enforceable, the latest one counts, and the dispute is dated by that ruling. A dispute with no such ruling is dated by its latest ruling of any kind.

#### 2. Columns in the Rulings sheet

| Column                    | Meaning                                                                                                                                                                                                                                                |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ruling_id                 | R001 to R166. Roughly by date. Rulings found late are at the end.                                                                                                                                                                                      |
| court, docket_no, caption | As they appear on the ruling. Clerks are not consistent about docket numbers or party names and we did not make them so.                                                                                                                               |
| decision_date             | Date the ruling was entered.                                                                                                                                                                                                                           |
| agreement_date            | Date of the first agreement in the file that contains a covenant.                                                                                                                                                                                      |
| occupation                | What the worker did for the employer.                                                                                                                                                                                                                  |
| status                    | Employee or independent contractor, from the caption or agreement.                                                                                                                                                                                     |
| pay_vs_AWW                | Worker’s average weekly pay in the last year of the job, above or below the average weekly wage of the Commonwealth for that year (the figure published under Code § 65.2-500). From pleadings, exhibits or findings.                                  |
| term_mo, radius_mi        | Length in months and radius in miles. Radius blank if the covenant is statewide.                                                                                                                                                                       |
| activity                  | What work the covenant forbids. *any capacity*: the clause bars any job with, or any service to, a competitor. *same/similar duties*: the clause is limited to the kind of work the worker did. *not quoted*: we cannot tell from what is in the file. |
| law                       | State whose law was applied, as far as the coder could tell.                                                                                                                                                                                           |
| posture                   | Procedural setting in which the ruling was made.                                                                                                                                                                                                       |
| outcome                   | 1 if the employer prevailed on the matter ruled on, in whole or substantial part. 0 if it did not.                                                                                                                                                     |
| note                      | Coder’s one-line summary of the ruling.                                                                                                                                                                                                                |

Inj. is injunction, PI preliminary injunction, TRO temporary restraining order, R&R a magistrate judge’s report and recommendation, ltr op. letter opinion.

#### 3. Sources sheet

Where each copy came from, who obtained it and when, and anything that the source told us.

#### 4. Double coding

Fifty rulings drawn at random were coded separately by JG and MM from the file copies, without discussion, for *outcome*, *posture* and *activity*. The results are in double_coded_50.csv. Where they differed on *outcome*, the sheet carries JG’s entry.

## HCNC\_rulings\_v7.xlsx

[Open the file](inputs/HCNC_rulings_v7.xlsx) · Excel workbook, 31 KB

**Sheet: Rulings**

| ruling\_id | court | docket\_no | caption | decision\_date | agreement\_date | occupation | status | pay\_vs\_AWW | term\_mo | radius\_mi | activity | law | posture | outcome | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R001 | City of Chesapeake Cir. Ct. | CL13006374-00 | Deep Creek Pain &amp; Spine, P.C. v. Gooch | 2014-04-28 | 2012-04-27 | physician | employee | above | 24 | 20 | not quoted | Virginia | Bench trial | 0 | Covenant held unenforceable from the bench; clause not reproduced in order. Ltr op., 3 pp. |
| R002 | E.D. Va. (Norfolk) | 2:14-cv-00075 | Warwick River Physical Therapy, LLC v. Alvarado | 2014-07-21 | 2011-10-10 | physical therapist assistant | employee | below | 12 | 25 | not quoted | Virginia | Prelim. inj. | 0 | PI denied: no irreparable harm. Ct stops there. Order w/ short findings. |
| R003 | Spotsylvania Cir. Ct. | CL14005205-00 | Chancellor Cardiology Grp., P.C. v. Cosby | 2014-07-29 | 2011-05-10 | physician assistant | employee | above | 18 | 50 | any capacity | Virginia | Default | 1 | Default judgment, no appearance by defendant. |
| R004 | Henrico Cir. Ct. | CL14001346-00 | Fall Line Med. Grp., P.C. v. Moncure | 2014-09-02 | 2012-10-09 | physician | employee | above | 18 | 10 | same/similar duties | Virginia | Prelim. inj. | 1 | PI granted. Likely to succeed: restraint confined to same services in the county. |
| R005 | City of Virginia Beach Cir. Ct. | CL14002093-00 | First Landing Neurology, P.C. v. Okafor | 2014-10-09 | 2010-05-17 | physician | employee | above | 24 | 25 | any capacity | Virginia | Demurrer | 1 | See Excerpt 17. |
| R006 | Albemarle Cir. Ct. | CL14005006-00 | Monticello Ave. Pain &amp; Spine, P.C. v. Xiong | 2014-10-30 | 2011-11-28 | registered nurse | employee | below | 24 | 5 | same/similar duties | Virginia | Prelim. inj. | 1 | Likely enforceable, narrow as to duties. PI granted through trial. Hrg transcript. |
| R007 | City of Norfolk Cir. Ct. | CL14004471-00 | Tidewater Pain &amp; Spine, P.C. v. Vaden | 2014-12-04 | 2010-09-13 | nurse practitioner | employee | above | 24 | 25 | any capacity | Virginia | Demurrer | 1 | Demurrer overruled; evidence needed. |
| R008 | Albemarle Cir. Ct. | CL14002428-00 | Blue Ridge Eye Physicians, P.C. v. Minor | 2015-01-12 | 2013-03-19 | optometrist | employee | above | 36 | 25 | any capacity | Virginia | Summary judgment | 1 | Enforced against seller of practice; part of purchase price allocated to covenant. |
| R009 | City of Chesapeake Cir. Ct. | CL14000536-00 | Tidewater Urology, P.C. v. Claiborne | 2015-01-19 | 2014-05-15 | physician | employee | above | 24 | 25 | same/similar duties | Virginia | Prelim. inj. | 0 | Denied. Employer waited five months to file. Merits not addressed. Order only. |
| R010 | Loudoun Cir. Ct. | CL14005303-00 | Goose Creek Orthodontics, PLC v. Reyes | 2015-01-23 | 2009-09-10 | dentist | employee | above | 12 | 10 | same/similar duties | Virginia | Demurrer | 1 | Demurrer overruled, answer due in 21 days. 7 pp. |
| R011 | Chesterfield Cir. Ct. | CL14003956-00 | Fall Line Med. Grp., P.C. v. Wickham | 2015-03-23 | 2012-01-09 | physician | employee | above | 18 | 50 | any capacity | Virginia | Demurrer | 1 | Demurrer overruled. Reasonableness needs evidence. |
| R012 | Spotsylvania Cir. Ct. | CL14002749-00 | Mattaponi Dental Partners, PLLC v. Orrock | 2015-05-18 | 2010-12-06 | dentist | employee | above | 12 | 50 | any capacity | Virginia | Bench trial | 1 | Upheld. Covenant given by selling dentist in asset purchase, greater latitude allowed. |
| R013 | Henrico Cir. Ct. | CL15007892-00 | Lakeside Pediatrics, PLC v. Toone | 2015-06-10 | 2014-03-12 | nurse practitioner | employee | above | 36 | 30 | any capacity | Virginia | Plea in bar / evid. hrg | 0 | Covenant fails. Functional sweep not tied to any legitimate interest shown. 11 pp. |
| R014 | W.D. Va. (Charlottesville) | 3:15-cv-00331 | Rivanna Orthodontics, PLC v. Dandridge | 2015-07-17 | 2012-03-20 | dentist | indep. contractor | above | 12 | 30 | any capacity | Virginia | Prelim. inj. | 0 | PI denied: employer unlikely to show the all-employment bar is reasonable. Hrg transcript. |
| R015 | Henrico Cir. Ct. | CL14006152-00 | Tuckahoe Behavioral Health, LLC v. Nakamura | 2015-07-30 | 2012-11-08 | nurse practitioner | employee | above | 6 | 10 | not quoted | Virginia | TRO/temp. inj. | 1 | TRO granted 10 days to hold things in place. No discussion of validity. Ltr op. |
| R016 | E.D. Va. (Richmond) | 3:15-cv-00896 | Southside Allergy &amp; Asthma, P.C. v. Grayson | 2015-08-03 | 2010-05-17 | LPN | employee | below | 18 | 10 | any capacity | Virginia | Bench trial | 0 | Not enforceable: employer could not justify restraint on every kind of employment. |
| R017 | Spotsylvania Cir. Ct. | CL15003017-00 | Rappahannock Orthopaedics, P.C. v. Waddell | 2015-08-12 | 2011-07-18 | physician | employee | above | 24 | 10 | same/similar duties | Virginia | Prelim. inj. | 1 | PI granted, likely valid; confined to orthopaedic surgery. 11 pp. |
| R018 | City of Richmond Cir. Ct. | CL14004208-00 | James River Hearing &amp; Balance, LLC v. Gentry | 2015-08-31 | 2012-07-30 | audiologist | employee | above | 24 | 15 | any capacity | Virginia | Default | 1 | Default judgment, no appearance by defendant. 11 pp. |
| R019 | W.D. Va. (Roanoke) | 7:14-cv-00340 | New River Physical Therapy, LLC v. Huynh | 2015-09-08 | 2010-10-29 | physical therapist | employee | above | 24 | 30 | same/similar duties | Virginia | Prelim. inj. | 1 | PI granted. Likelihood of success found on reasonableness of the covenant. |
| R020 | Albemarle Cir. Ct. | CL14001125-00 | Rivanna Anesthesia Assocs., P.C. v. Roane | 2015-09-08 | 2013-07-17 | CRNA | employee | above | 12 | 25 | not quoted | Virginia | Demurrer | 1 | Overruled; cannot be decided on the pleadings. |
| R021 | Spotsylvania Cir. Ct. | CL15002492-00 | Lake Anna Radiology, P.C. v. Furrow | 2015-09-17 | 2009-10-20 | radiologic technologist | employee | below | 24 | 50 | not quoted | Virginia | Demurrer | 0 | Sustained. Wrong entity sued; leave to amend. Ltr op. |
| R022 | City of Norfolk Cir. Ct. | CL14002596-00 | Tidewater Hearing &amp; Balance, LLC v. Pollard | 2015-10-02 | 2014-11-03 | hearing-aid technician | employee | below | 24 | 15 | any capacity | Virginia | Demurrer | 1 | Overruled. Complaint pleads a covenant and a breach; rest is for trial. Order only. |
| R023 | Henrico Cir. Ct. | CL15005878-00 | Lakeside Urology, P.C. v. Lipscomb | 2015-10-12 | 2013-08-15 | phlebotomist | employee | below | 12 | 15 | any capacity | Virginia | Bench trial | 0 | Ct declines to enforce; restraint reaches administrative and janitorial jobs. |
| R024 | City of Norfolk Cir. Ct. | CL14-4471 | Tidewater Pain v. Vaden | 2015-10-21 | 2010-09-13 | nurse practitioner | employee | above | 24 | 25 | any capacity | Virginia | Bench trial | 0 | Ct declines to enforce; bar on 'any' work for a competitor not justified by evidence. 11 pp. |
| R025 | Chesterfield Cir. Ct. | CL15005996-00 | Southside Behavioral Health, LLC v. Lacy | 2015-11-03 | 2015-02-23 | nurse practitioner | employee | above | 6 | 15 | any capacity | Virginia | Prelim. inj. | 0 | PI denied. Probably overbroad in function. |
| R026 | Fairfax Cir. Ct. | CL15008123-00 | Great Falls Pediatric Dentistry, PLLC v. Yoon | 2015-11-19 | 2012-04-30 | dentist | employee | above | 24 | 5 | same/similar duties | Virginia | Demurrer | 1 | Overruled. 11 pp. |
| R027 | Albemarle Cir. Ct. | CL14002067-00 | Crozet Dermatology Assocs., P.C. v. Slaughter | 2015-12-14 | 2015-02-13 | nurse practitioner | employee | above | 6 | 15 | any capacity | Virginia | Bench trial | 0 | Unenforceable. Would bar work in jobs unrelated to what she did for employer. |
| R028 | W.D. Va. (Roanoke) | 7:15-cv-00158 | Dan River Dental Partners, PLLC v. Burruss | 2016-01-11 | 2013-02-05 | dental hygienist | employee | below | 6 | 15 | any capacity | Virginia | Prelim. inj. | 0 | PI denied: employer unlikely to show the all-employment bar is reasonable. |
| R029 | City of Chesapeake Cir. Ct. | CL15003726-00 | Tidewater Radiology, P.C. v. Ahmadi | 2016-01-18 | 2011-12-22 | sonographer | employee | above | 6 | 10 | not quoted | Virginia | Prelim. inj. | 0 | PI denied. Lost revenue can be repaid in damages; covenant not reached. |
| R030 | W.D. Va. (Roanoke) | 7:15-cv-00635 | Roanoke Valley Dental Partners, PLLC v. Tabb | 2016-02-09 | 2012-05-29 | dentist | employee | above | 36 | 5 | not quoted | Virginia | Bench trial | 1 | Covenant upheld from the bench after hearing; order recites findings but not the clause. Ltr op., 3 pp. |
| R031 | W.D. Va. (Roanoke) | 7:15-cv-00604 | Patapsco Therapy Staffing, Inc. v. Wampler | 2016-03-09 | 2013-11-04 | physical therapist | employee | above | 12 | 25 | any capacity | see op. | Prelim. inj. | 1 | See Excerpt 21. |
| R032 | City of Richmond Cir. Ct. | CL15003940-00 | James River Orthodontics, PLC v. Vandegrift | 2016-04-20 | 2014-10-03 | dentist | employee | above | 24 | 20 | same/similar duties | Virginia | Consent order | 1 | Consent injunction, case dismissed agreed. |
| R033 | City of Roanoke Cir. Ct. | CL15001190-00 | Blue Ridge Women's Health, PLLC v. Shelor | 2016-05-20 | 2011-03-14 | nurse practitioner | employee | above | 24 | 25 | any capacity | Virginia | Bench trial | 1 | See Excerpt 2. |
| R034 | Spotsylvania Cir. Ct. | CL15-3017 | Rappahannock Orthopaedics v. Waddell, M.D. | 2016-06-15 | 2011-07-18 | physician | employee | above | 24 | 10 | same/similar duties | Virginia | Bench trial | 1 | PI made permanent for balance of term. Covenant reasonable. Ltr op. |
| R035 | Henrico Cir. Ct. | CL15003825-00 | Lakeside Allergy &amp; Asthma, P.C. v. Mbeki | 2016-08-04 | 2013-10-29 | nurse practitioner | employee | above | 6 | 5 | same/similar duties | Virginia | Demurrer | 1 | Dem. overruled, one-line order. |
| R036 | City of Lynchburg Cir. Ct. | CL15003442-00 | Timberlake Family Practice, Inc. v. Keeling | 2016-08-30 | 2014-10-03 | nurse practitioner | employee | above | 24 | 10 | same/similar duties | Virginia | Demurrer | 1 | Overruled. Complaint pleads a covenant and a breach; rest is for trial. Hrg transcript. |
| R037 | E.D. Va. (Richmond) | 3:16-cv-00290 | Dominion Vein Ctrs., P.C. v. Castellano | 2016-09-02 | 2013-06-03 | sonographer | employee | above | 24 | 50 | any capacity | Virginia | Prelim. inj. (R&amp;R) | 0 | Mag. J. recommends PI be denied; covenant likely overbroad, any position. |
| R038 | E.D. Va. (Alexandria) | 1:16-cv-00236 | Quantico Women's Health, PLLC v. Ueda | 2016-09-19 | 2015-11-19 | nurse practitioner | employee | above | 12 | 25 | same/similar duties | Virginia | Rule 12(b)(6) | 1 | 12(b)(6) denied. Factual record needed. |
| R039 | City of Roanoke Cir. Ct. | CL16005362-00 | Roanoke Valley Family Practice, Inc. v. Vo | 2016-10-24 | 2015-06-30 | registered nurse | employee | below | 12 | 5 | same/similar duties | Virginia | Demurrer | 1 | Overruled. Complaint pleads a covenant and a breach; rest is for trial. |
| R040 | Fairfax Cir. Ct. | CL-2015-8123 | Great Falls Pediatric Dentistry v. Yoon, D.D.S. | 2016-10-27 | 2012-04-30 | dentist | employee | above | 24 | 5 | same/similar duties | Virginia | Bench trial | 1 | Covenant upheld; 5 mi., pediatric dentistry only. Injunction to 3/31/17. Order only. |
| R041 | E.D. Va. (Norfolk) | 2:16-cv-00591 | Ghent Pediatrics, PLC v. Kessler | 2016-11-09 | 2015-12-16 | physician assistant | employee | above | 24 | 10 | any capacity | Virginia | Rule 12(b)(6) | 1 | 12(b)(6) denied. Factual record needed. |
| R042 | Rockingham Cir. Ct. | CL16003900-00 | Cross Keys Urology, P.C. v. Archer | 2016-11-23 | 2012-04-05 | phlebotomist | employee | below | 36 | 15 | same/similar duties | Virginia | Demurrer | 1 | Overruled, citing Assurance Data; set for evidentiary hearing. |
| R043 | Montgomery Cir. Ct. | CL16000371-00 | New River Anesthesia Assocs., P.C. v. Yeatts | 2016-12-01 | 2013-01-07 | CRNA | employee | above | 12 | 20 | same/similar duties | Virginia | Consent order | 1 | See Excerpt 19. |
| R044 | Fairfax Cir. Ct. | CL16002813-00 | Potomac Nurse Staffing, LLC v. Callahan | 2016-12-02 | 2015-03-09 | registered nurse | employee | above | 24 | 20 | same/similar duties | Virginia | Bench trial | 1 | Enforceable. Employer carried its burden on all three elements. Fees under contract. |
| R045 | Hanover Cir. Ct. | CL16000285-00 | Mechanicsville Fertility Ctr., P.C. v. Chaudhry | 2017-01-09 | 2013-07-01 | physician | indep. contractor | above | 24 | 15 | not quoted | Virginia | Demurrer | 1 | Overruled, citing Assurance Data; set for evidentiary hearing. |
| R046 | W.D. Va. (Roanoke) | 7:16-cv-00311 | Blue Ridge Women's Health, PLLC v. Vargas | 2017-01-17 | 2012-04-26 | nurse practitioner | employee | above | 12 | 10 | any capacity | Virginia | Summary judgment | 0 | Void as overbroad in function. No evidence why non-clinical work for a competitor hurts the practice. |
| R047 | City of Roanoke Cir. Ct. | CL16000424-00 | Grandin Chiropractic, P.C. v. Sizemore | 2017-01-23 | 2013-07-03 | chiropractor | employee | above | 24 | 25 | same/similar duties | Virginia | Summary judgment | 1 | Covenant reasonable in function, radius and term taken together. Injunction entered. |
| R048 | W.D. Va. (Charlottesville) | 3:16-cv-00835 | Blue Ridge Hearing &amp; Balance, LLC v. Nuckols | 2017-01-24 | 2014-02-05 | audiologist | employee | above | 12 | 5 | any capacity | Virginia | Consent order | 1 | Agreed order, no findings. 11 pp. |
| R049 | Rockingham Cir. Ct. | CL16000170-00 | Skyline Urgent Care, LLC v. Hundley | 2017-03-01 | 2014-05-12 | physician | indep. contractor | above | 24 | 50 | same/similar duties | Virginia | Prelim. inj. | 0 | PI denied; ct doubts employer can justify two-year, 50-mi. reach. Unlikely to succeed on covenant. |
| R050 | E.D. Va. (Richmond) | 3:16-cv-00107 | Nottoway Urgent Care, LLC v. Jeter | 2017-05-02 | 2015-07-16 | phlebotomist | employee | below | 24 | 15 | not quoted | Virginia | Summary judgment | 0 | Covenant held unenforceable from the bench; clause not reproduced in order. |
| R051 | Fairfax Cir. Ct. | CL17007454-00 | Annandale Home Health, LLC v. Jamerson | 2017-06-02 | 2015-08-12 | LPN | employee | below | 12 | 25 | any capacity | Virginia | Demurrer | 1 | Demurrer overruled, answer due in 21 days. |
| R052 | Prince William Cir. Ct. | CL16004637-00 | Bull Run Family Practice, Inc. v. Dillard | 2017-06-06 | 2013-10-30 | physician | employee | above | 24 | 5 | any capacity | Virginia | Bench trial | 1 | Upheld notwithstanding 'any capacity' wording; two-physician practice, 5 mi., ct sees no realistic overreach. |
| R053 | Rockingham Cir. Ct. | CL16002264-00 | Shenandoah Urgent Care, LLC v. Corbin | 2017-06-19 | 2013-11-14 | registered nurse | employee | below | 12 | 30 | same/similar duties | Virginia | Consent order | 1 | Agreed order; defendant to stay out of two ZIP codes for 6 months. |
| R054 | E.D. Va. (Norfolk) | 2:16-cv-00825 | Peninsula Home Health, LLC v. Utz | 2017-08-21 | 2016-09-19 | home health aide | employee | below | 24 | 15 | not quoted | Virginia | Rule 12(b)(6) | 1 | 12(b)(6) denied. Factual record needed. |
| R055 | City of Newport News Cir. Ct. | CL17001851-00 | Denbigh Nurse Staffing, LLC v. Gaines | 2017-08-30 | 2014-08-21 | registered nurse | employee | above | 36 | 10 | same/similar duties | Virginia | Demurrer | 1 | Demurrer overruled. Reasonableness needs evidence. |
| R056 | Henrico Cir. Ct. | CL16002874-00 | James River Dermatology Assocs., P.C. v. Brandt | 2017-09-14 | 2012-08-01 | physician | employee | above | 24 | 10 | same/similar duties | Virginia | Bench trial | 0 | See Excerpt 1. |
| R057 | W.D. Va. (Charlottesville) | 3:16-cv-00208 | Piedmont Gastroenterology, P.C. v. Tunstall | 2017-10-26 | 2013-07-29 | registered nurse | employee | below | 12 | 15 | any capacity | Virginia | Rule 12(b)(6) | 1 | Motion denied; complaint gives fair notice. |
| R058 | W.D. Va. (Roanoke) | 7:17-cv-00068 | New River Pain &amp; Spine, P.C. v. Ashby | 2017-11-13 | 2012-12-03 | physician assistant | employee | above | 18 | 15 | any capacity | Virginia | Rule 12(b)(6) | 1 | 12(b)(6) denied. Factual record needed. Ltr op. |
| R059 | Chesterfield Cir. Ct. | CL17000588-00 | Southside Urgent Care, LLC v. Pannell | 2018-02-08 | 2014-10-06 | physician assistant | employee | above | 12 | 25 | same/similar duties | Virginia | Bench trial | 0 | Ltr op. Unenforceable: 25 mi. from each of 8 clinics, she worked at one. |

… (107 more rows in the original file)

**Sheet: Sources**

| ruling\_id | source | obtained | by | remarks |
|---|---|---|---|---|
| R001 | Clerk's office search | 2024-05-18 | MM |   |
| R002 | PACER | 2024-01-07 | JG | Public file. Exhibits not copied |
| R003 | Clerk's office search | 2023-12-08 | RH |   |
| R004 | Fall Line files, via R. Ward (Univ. Counsel) | 2024-05-03 | JG | Copy illegible at p. 3; reordered, OK |
| R005 | Clerk's office search | 2024-04-15 | JG |   |
| R006 | Clerk's office search | 2023-11-30 | RH |   |
| R007 | Clerk's office search | 2024-04-21 | JG |   |
| R008 | Contributed by counsel (2023-24 bar survey) | 2024-05-04 | MM | Hearing transcript purchased |
| R009 | Contributed by counsel (2023-24 bar survey) | 2024-01-18 | JG |   |
| R010 | Clerk's office search | 2023-10-02 | JG | Clerk asks for a copy of the article |
| R011 | Fall Line files, via R. Ward (Univ. Counsel) | 2024-02-17 | JG |   |
| R012 | Clerk's office search | 2024-03-05 | RH |   |
| R013 | Contributed by counsel (2023-24 bar survey) | 2023-10-12 | MM |   |
| R014 | PACER | 2024-01-17 | JG |   |
| R015 | Clerk's office search | 2024-01-05 | JG |   |
| R016 | PACER | 2024-04-20 | MM | Clerk asks for a copy of the article |
| R017 | Contributed by counsel (2023-24 bar survey) | 2023-11-22 | JG | Clerk charged \$0.50/page, paid 2/14/24 |
| R018 | Clerk's office search | 2023-10-23 | JG | Clerk asks for a copy of the article |
| R019 | PACER | 2023-12-15 | RH |   |
| R020 | Clerk's office search | 2024-01-19 | RH |   |
| R021 | Clerk's office search | 2024-05-15 | MM |   |
| R022 | Clerk's office search | 2024-02-11 | JG | Clerk charged \$0.50/page, paid 2/14/24 |
| R023 | Clerk's office search | 2023-10-06 | RH |   |
| R024 | Clerk's office search | 2024-03-18 | RH |   |
| R025 | Clerk's office search | 2024-03-01 | RH |   |
| R026 | Contributed by counsel (2023-24 bar survey) | 2024-04-16 | MM |   |
| R027 | Clerk's office search | 2023-11-08 | RH |   |
| R028 | PACER | 2023-11-09 | MM |   |
| R029 | Clerk's office search | 2023-11-17 | JG |   |
| R030 | PACER | 2024-01-16 | JG |   |
| R031 | PACER | 2024-02-03 | MM |   |
| R032 | Clerk's office search | 2023-10-09 | JG |   |
| R033 | Contributed by counsel (2023-24 bar survey) | 2024-04-07 | MM |   |
| R034 | Contributed by counsel (2023-24 bar survey) | 2024-04-09 | MM |   |
| R035 | Clerk's office search | 2024-05-21 | MM |   |
| R036 | Clerk's office search | 2023-12-06 | JG |   |
| R037 | PACER | 2024-06-05 | JG |   |
| R038 | PACER | 2023-12-10 | RH |   |
| R039 | Clerk's office search | 2024-04-16 | RH |   |
| R040 | Contributed by counsel (2023-24 bar survey) | 2024-01-03 | JG |   |
| R041 | PACER | 2023-12-19 | JG | Second copy rec'd 5/6/24, identical |
| R042 | Clerk's office search | 2024-03-09 | MM |   |
| R043 | Contributed by counsel (2023-24 bar survey) | 2024-01-26 | JG |   |
| R044 | Clerk's office search | 2024-02-06 | JG |   |
| R045 | Contributed by counsel (2023-24 bar survey) | 2024-01-07 | JG |   |
| R046 | PACER | 2023-12-22 | JG |   |
| R047 | Clerk's office search | 2024-01-10 | RH |   |
| R048 | PACER | 2024-04-17 | JG |   |
| R049 | Contributed by counsel (2023-24 bar survey) | 2024-06-05 | MM | Clerk charged \$0.50/page, paid 2/14/24 |
| R050 | PACER | 2023-11-11 | JG |   |
| R051 | Clerk's office search | 2024-05-04 | JG | Clerk asks for a copy of the article |
| R052 | Clerk's office search | 2023-10-26 | JG |   |
| R053 | Clerk's office search | 2023-11-24 | RH |   |
| R054 | PACER | 2023-11-26 | MM |   |
| R055 | Clerk's office search | 2023-10-21 | JG |   |
| R056 | Contributed by counsel (2023-24 bar survey) | 2024-02-09 | JG |   |
| R057 | PACER | 2024-02-01 | RH |   |
| R058 | PACER | 2024-04-19 | JG |   |
| R059 | Contributed by counsel (2023-24 bar survey) | 2024-02-10 | JG | Clerk charged \$0.50/page, paid 2/14/24 |

… (107 more rows in the original file)

## MAJLHP\_author\_instructions\_2026.pdf

[Open the file](inputs/MAJLHP_author_instructions_2026.pdf) · PDF, 41 KB

```
--- page 1 of 2 ---
Mid-Atlantic Journal of Law and the Health Professions
Instructions for authors (revised January 2026)
The Journal is peer reviewed and appears four times a year. Its readers are law teachers, health 
lawyers, hospital and practice counsel, and people in government who write and apply health law. 
About a third are not lawyers.
Length and form
Articles run to 7,000 words at most, counting text and footnotes but not the abstract, tables or 
figure captions. We hold authors to this. Shorter is welcome, though an article under 5,000 words 
is usually better placed as a Comment.
Abstract of no more than 200 words. It should state the finding and not merely announce the 
topic.
Tables and figures, four in total. Each must be readable without the text. Figures should be 
legible in black and white.
Footnotes, not endnotes, in Bluebook form for law reviews. Our student editors pull every source 
before publication. If you could not check a citation, a pinpoint or a quotation against the source, 
put [verify] after it and they will start there. A flagged citation counts for nothing against you. A 
wrong one that is not flagged does.
Currency
Articles state the law as of the date given in the first footnote. For the Winter 2026–27 issue that 
date is December 31, 2025. Our editors add a note at proof on any later legislation, including the 
2026 session of the General Assembly. Authors need not cover it.
Empirical work
State how cases were found, what was left out and why, and what was coded. Report the number 
of observations behind every percentage. For variables coded by hand, report a chance-corrected 
measure of agreement between coders. Give an interval or exact test with any comparison on 
which the article relies.
Data. Authors supply the coded data and the analysis with the revised manuscript. On acceptance 
we post the file on the Journal’s public website exactly as received. Please make sure it can be.
Sources with restrictions
The Journal does not publish material in breach of a court order, a seal, or a promise made to a 
source.
1

--- page 2 of 2 ---
Disclosure
The first footnote must disclose funding, and any financial, employment or institutional tie 
between an author, or an author’s employer, and a person or entity whose conduct or litigation the 
article studies. A tie is not a bar to publication. Failure to disclose one is.
Revised manuscripts
Send (1) a clean revised manuscript in Word, (2) a response memorandum in Word, addressed to 
the editor, that takes up each point made by the editor and the reviewers, and (3) the data file. 
Authors need not accept every suggestion. If you decline one, say why. The response 
memorandum is sent to both reviewers.
2
```

## MAJLHP\_decision\_and\_reviews.pdf

[Open the file](inputs/MAJLHP_decision_and_reviews.pdf) · PDF, 49 KB

```
--- page 1 of 3 ---
Mid-Atlantic Journal of Law and the Health Professions
July 22, 2026
Professor Regina Hudson
Center for Health Law and Workforce Policy
Bellwood University of the Health Sciences
Richmond, Virginia
Re: MS 26-0417, “The Statute That Worked: Virginia’s 2020 Noncompete Law and the 
Decline of Covenant Enforcement in Health Care”
Dear Professor Hudson:
Two reviewers have now read your article and their reports are attached. Both like it, and so do I. 
I am glad to invite a revision. If the revision answers the reports I expect to accept it without 
sending it out again, and I have set aside the first place in the Winter 2026–27 issue.
What caught us all is the finding. It is rare to see a statute’s effect so clearly, and a drop from 62 
to 38 percent is a number that people will remember and repeat. Two members of the General 
Assembly’s staff have asked me, after seeing the title on our forthcoming list, when they can read 
it. Please keep that result at the front.
A few requests of my own:
1.
Length. The article must stay within 7,000 words with footnotes. I know that the 
reviewers between them ask for more than will fit. Use your judgment.
2.
Tables. Four tables and figures at most.
3.
Part V. The advice to employers and workers is the part our practicing readers will turn to 
first. Please make it more concrete.
4.
Title. I like it. If you want to change it, tell me soon, since the issue will be announced in 
October.
Our instructions for authors are enclosed. They were revised in January, so please look at them 
afresh. I would like to have the revised manuscript, your response to the reports, and the data file 
by Monday, August 31, 2026.
With thanks for sending us such interesting work,
Scott Kelley
Editor
cc: Margaret Peterson, Managing Editor
1

--- page 2 of 3 ---
Reviewer 1
This is a lively paper on a good subject and I recommend publication after revision. I teach 
contracts and employment law and will leave the numbers to others.
1.1 The doctrinal part is thin for a law journal. The three elements are named and then dropped. 
Virginia’s modern cases are above all about the first of them, what work the covenant forbids. The 
paper has almost nothing to say on it, and Table 3 looks only at time and distance. Do the author’s 
data speak to it?
1.2 The paper would gain a great deal from a comparison with other states. I would like to see a 
table of all fifty states and the District of Columbia, showing for each whether it has a statute, 
whom the statute covers, and how its courts treat physicians.
1.3 Please quote more from the trial court rulings. They are the most original thing in the paper, 
since nobody else has read them. The line from the Hanover County case about “the return of a 
loan” is wonderful. I would open the article with it and say more about who the parties were and 
what became of them.
1.4 Part V should say what a practice’s lawyer ought to do differently on Monday morning.
2

--- page 3 of 3 ---
Reviewer 2
The paper asks an important question, has new data, and gets a large and interesting answer. I am 
an economist. My comments go to the analysis, and with the exception of 2.4 they should be easy 
to deal with.
2.1 The author is too modest. The effective date was set by the legislature for reasons unconnected 
with any of these cases. That is a natural experiment and the paper should say without hedging 
that the statute caused the decline. I would put the word in the abstract.
2.2 A comparison of two percentages will not satisfy readers in my field. The author should 
estimate a logistic regression of enforcement on a post-2020 indicator with controls for 
occupation, court, judicial circuit, posture, term, radius, activity, worker status, pay, employer 
type and year. I make this a condition of my recommendation.
2.3 The author overlooks the 2025 amendment, which extended the statute to employees who are 
entitled to overtime pay whatever their weekly earnings. Most hourly nurses, therapists’ assistants 
and technicians are therefore now covered. The author should recode all such workers in the post-
2020 group as covered by the statute and report results for them separately. I expect the effect will 
be even larger.
2.4 I would like to know more about how reliable the coding is. The text gives one number.
2.5 The finding in Part IV.B, that high earners benefited too, is the most striking in the paper. It 
deserves more space and should be mentioned in the title or the first paragraph.
3
```

## article\_draft\_v4.docx

[Open the file](inputs/article_draft_v4.docx) · Word document, 17 KB

**Abstract.** On July 1, 2020, Virginia prohibited employers from enforcing covenants not to compete against low-wage employees. Did it matter? This Article reports the first systematic study of noncompete rulings in one industry, health care, before and after the statute. Using an original dataset of 166 rulings by Virginia’s circuit courts and the federal courts sitting in Virginia from 2014 through 2025, I find that courts enforced health-care noncompetes 62 percent of the time before the statute and only 38 percent of the time after it. The drop of 24 percentage points is large, is statistically significant, and appears in state and federal court alike. A short statute changed how judges treat these covenants across the whole health-care workforce. Other states should copy it.

#### I. Introduction

A physician assistant gives notice on a Friday. By the next Wednesday she has a letter from her former employer’s lawyer. The letter quotes a paragraph she signed six years earlier, on her first morning, between the parking form and the dental plan. It says that for two years she may not work for any competing practice within twenty-five miles. She has a mortgage, a child in fourth grade, and a job offer eleven miles away. She also has several hundred patients who expect to see her in the fall.

What happens to her depends on what a court would do with that paragraph. Legislatures have taken a growing interest in the question, and Virginia’s answered it in 2020 with Code section 40.1-28.7:8.[^2] Supporters said the statute would free workers to change jobs. Skeptics said that it was narrow and that courts would go on as before. Nobody has had the evidence to say who was right.

This Article supplies the evidence. With two research assistants I collected every ruling we could find, 166 in all, in which a Virginia circuit court or a federal court sitting in Virginia ruled for or against an employer that was trying to enforce a noncompete against a health-care worker. The rulings run from January 2014 to December 2025. The result is plain. Before July 1, 2020, courts enforced 59 of 95 covenants (62 percent). After that date they enforced 27 of 71 (38 percent). A difference of that size would arise by chance about three times in a thousand.

The Article proceeds in four parts. Part II describes the law. Part III describes the data. Part IV presents the results. Part V draws lessons for other legislatures.

#### II. Virginia’s Law of Covenants Not to Compete

##### A. The common law before 2020

Virginia courts have policed covenants not to compete for generations. The test is stated in much the same way in every case. A covenant is enforceable if it is narrowly drawn to protect the employer’s legitimate business interest, is not unduly burdensome on the employee’s ability to earn a living, and does not offend public policy.[^3] In applying the test courts look to three features of the restraint, its function, its geographic scope and its duration, and they consider the three together.[^4]

Because a covenant is a contract and contracts are presumed valid, the former employee bears the burden of showing that the restraint is unreasonable.[^5] That allocation has practical importance in health care, where a departing nurse or therapist seldom has the means to develop a record about the employer’s market.

When a covenant goes too far in one respect, Virginia courts will usually trim it. Under the “blue pencil” doctrine a court may shorten the term or reduce the radius to what is reasonable and enforce the covenant as reduced.[^6] The doctrine gives employers little reason to draft with care, and it helps to explain why enforcement rates before 2020 were as high as they were.

The Supreme Court of Virginia’s decisions in the years just before our study period sent mixed signals. In *Omniplex* the Court refused to enforce a covenant that kept a security worker from any job with a competitor, even one unlike the job she had held.[^7] In *Home Paramount* it did the same for a pest-control employee, reaching a different result on language that it had upheld in 1989.[^8] Then in *Assurance Data* the Court turned back toward employers. It held that the covenants before it were enforceable notwithstanding the employee’s demurrer, and it reversed the trial court that had thrown them out.[^9] Lower courts took the message. In the early years of our data, employers won nearly every demurrer.

Trial judges said as much. As one circuit court put it in 2014, “the covenant is enforceable as written.”[^10] Four years later a Hanover County judge ordered a surgeon out of a twelve-mile circle for a year and gave the best short defense of physician noncompetes I have read: “A covenant that asks a physician to give up only what the practice gave him is not a restraint on his profession; it is the return of a loan.”[^11]

##### B. The statute

Section 40.1-28.7:8 took effect on July 1, 2020. It provides that no employer shall enter into, enforce, or threaten to enforce a covenant not to compete with any low-wage employee. A low-wage employee is, in general, one whose average weekly earnings fall below the average weekly wage of the Commonwealth. An employee may sue, and the Commissioner of Labor and Industry may assess civil penalties.

Because the statute forbids employers to “enforce” as well as to “enter into” a covenant, it governed every enforcement proceeding in the Commonwealth from its effective date forward. That makes the date a clean line. Rulings before July 1, 2020 were made without the statute. Rulings after it were made under the statute. The comparison of the two groups is a natural experiment.

##### C. Appeals and the federal rule

Two further points of background matter. First, few of these rulings are ever reviewed. An appeal from a circuit court in a civil case of this kind lies only by petition to the Supreme Court of Virginia, which grants a small share of the petitions it receives.[^12] For most health-care workers the circuit court is the last word.

Second, the Federal Trade Commission has since adopted a rule that bans nearly all noncompetes nationwide. The rule took effect on September 4, 2024.[^13] For employers subject to the Commission’s jurisdiction, Virginia’s statute now matters mainly as history. For the rest, including many nonprofit hospitals, it remains the governing law, and the results reported here have continuing force.

#### III. Data and Method

##### A. Collecting the rulings

We searched the civil files of twenty circuit courts and the dockets of the Eastern and Western Districts of Virginia. We included a ruling if it was issued between January 1, 2014 and December 31, 2025, if the employer sought to enforce a covenant not to compete, and if the defendant was a health-care worker. Health-care worker is defined broadly. The data include physicians, nurses, physician assistants, therapists, dentists, hygienists, pharmacists, technicians and aides. Some rulings came from the files of lawyers who answered a bar survey.

Table 1 shows where the rulings came from.

**Table 1. Rulings by court and period**

| Court                         | Before July 1, 2020 | On or after July 1, 2020 | Total |
|-------------------------------|---------------------|--------------------------|-------|
| Circuit courts of Virginia    | 73                  | 47                       | 120   |
| Court of Appeals of Virginia  | 0                   | 1                        | 1     |
| U.S. District Court, E.D. Va. | 12                  | 9                        | 21    |
| U.S. District Court, W.D. Va. | 10                  | 14                       | 24    |
| Total                         | 95                  | 71                       | 166   |

##### B. Coding

Each ruling was coded for court, date, occupation, the duration and radius of the covenant, and outcome. The outcome variable is called *enforced*. It equals 1 if the court enforced the covenant and 0 if it did not.

To test reliability, two coders independently coded a random sample of fifty rulings. They agreed on whether the covenant was enforced in 82 percent of them, which is high by the standards of the field.[^14]

##### C. Analysis

The analysis is simple by design. I compare the share of covenants enforced before and after July 1, 2020 and test the difference with Fisher’s exact test. Because the effective date of the statute had nothing to do with the merits of any pending case, no further controls are needed.

#### IV. Results

##### A. Enforcement fell by more than a third

Table 2 reports the main result.

**Table 2. Covenants enforced, before and after the statute**

|                          | Enforced | Not enforced | Total | Percent enforced |
|--------------------------|----------|--------------|-------|------------------|
| Before July 1, 2020      | 59       | 36           | 95    | 62.1             |
| On or after July 1, 2020 | 27       | 44           | 71    | 38.0             |
| Change                   |          |              |       | −24.1            |

*Note:* Fisher’s exact test, two-sided, p = 0.003.

Courts enforced 62 percent of covenants before the statute and 38 percent after. An employer’s chances went from better than even to worse than even. The decline appears in both court systems. In the circuit courts enforcement fell from 67 percent to 43 percent, and in federal court from 45 percent to 29 percent.

The size of the effect is worth a moment. Had the courts gone on enforcing at the earlier rate, employers would have won about 44 of the 71 rulings issued after the statute. They won 27. The statute therefore spared roughly seventeen Virginia health-care workers, in our data alone, from an order enforcing a noncompete.

##### B. High earners benefited too

The statute speaks of low-wage employees, and one might expect its effects to stop there. They did not. Among workers paid above the average weekly wage, most of them physicians, dentists and advanced practitioners, enforcement fell from 65 percent to 42 percent. I read this as a spillover. Once the General Assembly declared that noncompetes are suspect for some workers, judges grew suspicious of them for all. Scholars have long argued that statutes can shift the common law around them. Here is the proof.

##### C. Other features of the covenant mattered little

Table 3 asks whether shorter or tighter covenants were more likely to be enforced.

**Table 3. Percent enforced by covenant terms, all years**

| Covenant term                           | Percent enforced | n   |
|-----------------------------------------|------------------|-----|
| Twelve months or less                   | 53.5             | 71  |
| More than twelve months                 | 50.5             | 95  |
| Radius of fifteen miles or less         | 55.1             | 78  |
| Radius over fifteen miles, or statewide | 48.9             | 88  |

The differences are small and none approaches significance. Drafting, it seems, matters less than lawyers think. What mattered was the date.

#### V. Lessons

##### A. For legislatures

The lesson for other states is direct. A legislature that wants fewer noncompetes enforced against health-care workers need not ban them outright. Virginia’s statute fits on a page. It is limited to low-wage employees. It nevertheless cut enforcement by more than a third, for workers at every level of pay. States that are considering broader and more costly measures should look first at Virginia’s modest one.

##### B. For employers and workers

Employers should take from these results that a noncompete in a Virginia health-care contract is now a poor bet. A practice that once could expect to win three cases in five can now expect to lose three in five. Workers, for their part, should know that the odds have turned in their favor, whatever they earn and whenever they signed.

##### C. Limits

No study of judicial rulings is complete. Some circuit court rulings are not in writing, and some will have escaped our search. There is no reason to think that the missing rulings differ before and after 2020, however, and the effect reported here is too large to be explained by a few of them.

#### VI. Conclusion

Statutes are often passed and seldom measured. This one has been measured, and it worked. Virginia’s 2020 law reduced the enforcement of noncompetes in health care by 24 percentage points and did so for the physician as well as for the aide. The physician assistant with whom this Article began should still call a lawyer. Since July 1, 2020, she can expect the lawyer to have better news.

[^1]: Associate Professor of Health Law, Center for Health Law and Workforce Policy, Bellwood University of the Health Sciences, Richmond, Virginia. I thank Jerry Gonzalez and Mei Miller for research assistance. The author declares no conflict of interest. Data are on file with the author.

[^2]: Va. Code Ann. § 40.1-28.7:8.

[^3]: *Omniplex World Servs. Corp. v. U.S. Investigations Servs., Inc.*, 270 Va. 246, 618 S.E.2d 340 (2005).

[^4]: *Simmons v. Miller*, 261 Va. 561, 544 S.E.2d 666 (2001).

[^5]: *See Modern Env’ts, Inc. v. Stinnett*, 263 Va. 491, 561 S.E.2d 694 (2002).

[^6]: *See generally Motion Control Sys., Inc. v. East*, 262 Va. 33, 546 S.E.2d 424 (2001).

[^7]: *Omniplex*, 270 Va. 246.

[^8]: *Home Paramount Pest Control Cos. v. Shaver*, 282 Va. 412, 718 S.E.2d 762 (2011); *cf. Paramount Termite Control Co. v. Rector*, 238 Va. 171, 380 S.E.2d 922 (1989).

[^9]: *Assurance Data, Inc. v. Malyevac*, 286 Va. 137, 747 S.E.2d 804 (2013).

[^10]: *First Landing Neurology, P.C. v. Okafor*, No. CL14002093-00 (Va. Beach Cir. Ct. Oct. 9, 2014).

[^11]: *Seven Pines ENT, PLLC v. Delacroix*, No. CL17001466-00 (Hanover Cir. Ct. Nov. 2, 2018).

[^12]: The Court of Appeals of Virginia hears criminal, domestic relations, administrative and workers’ compensation appeals.

[^13]: Non-Compete Clause Rule, 89 Fed. Reg. 38,342 (May 7, 2024) (to be codified at 16 C.F.R. pt. 910).

[^14]: On the method generally see Mark A. Hall & Ronald F. Wright, *Systematic Content Analysis of Judicial Opinions*, 96 Calif. L. Rev. 63 (2008).

## double\_coded\_50.csv

[Open the file](inputs/double_coded_50.csv) · CSV table, 3 KB

| ruling\_id | outcome\_JG | outcome\_MM | posture\_JG | posture\_MM | activity\_JG | activity\_MM |
|---|---|---|---|---|---|---|
| R010 | 1 | 0 | Demurrer | Demurrer | same/similar duties | same/similar duties |
| R016 | 0 | 0 | Bench trial | Bench trial | any capacity | any capacity |
| R017 | 1 | 1 | Prelim. inj. | Prelim. inj. | same/similar duties | any capacity |
| R022 | 1 | 0 | Demurrer | Demurrer | any capacity | any capacity |
| R024 | 0 | 0 | Bench trial | Bench trial | any capacity | any capacity |
| R025 | 0 | 0 | Prelim. inj. | Prelim. inj. | any capacity | any capacity |
| R031 | 1 | 1 | Prelim. inj. | Prelim. inj. | any capacity | any capacity |
| R033 | 1 | 1 | Bench trial | Bench trial | any capacity | not quoted |
| R038 | 1 | 1 | Rule 12(b)(6) | Rule 12(b)(6) | same/similar duties | same/similar duties |
| R040 | 1 | 1 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R041 | 1 | 0 | Rule 12(b)(6) | Rule 12(b)(6) | any capacity | any capacity |
| R044 | 1 | 1 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R046 | 0 | 0 | Summary judgment | Summary judgment | any capacity | any capacity |
| R050 | 0 | 0 | Summary judgment | Summary judgment | not quoted | not quoted |
| R051 | 1 | 0 | Demurrer | Demurrer | any capacity | any capacity |
| R053 | 1 | 1 | Consent order | Consent order | same/similar duties | same/similar duties |
| R056 | 0 | 1 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R057 | 1 | 1 | Rule 12(b)(6) | Rule 12(b)(6) | any capacity | any capacity |
| R065 | 0 | 0 | Demurrer | Demurrer | same/similar duties | same/similar duties |
| R070 | 1 | 0 | TRO/temp. inj. | TRO/temp. inj. | same/similar duties | same/similar duties |
| R071 | 0 | 0 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R077 | 1 | 1 | TRO/temp. inj. | TRO/temp. inj. | any capacity | any capacity |
| R078 | 1 | 0 | Demurrer | Demurrer | same/similar duties | same/similar duties |
| R082 | 1 | 1 | Bench trial | Bench trial | any capacity | any capacity |
| R083 | 1 | 1 | Demurrer | Demurrer | not quoted | not quoted |
| R088 | 0 | 0 | Summary judgment | Summary judgment | same/similar duties | same/similar duties |
| R101 | 0 | 0 | Rule 12(b)(6) | Rule 12(b)(6) | any capacity | any capacity |
| R102 | 0 | 0 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R103 | 1 | 1 | Bench trial | Bench trial | any capacity | any capacity |
| R109 | 1 | 0 | Consent order | Consent order | any capacity | any capacity |
| R110 | 0 | 0 | Summary judgment | Summary judgment | any capacity | any capacity |
| R112 | 1 | 1 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R113 | 1 | 1 | TRO/temp. inj. | TRO/temp. inj. | any capacity | any capacity |
| R114 | 1 | 1 | Bench trial | Bench trial | not quoted | not quoted |
| R116 | 1 | 1 | Prelim. inj. | Prelim. inj. | same/similar duties | same/similar duties |
| R117 | 0 | 0 | Appeal | Appeal | any capacity | any capacity |
| R130 | 0 | 0 | Prelim. inj. | Prelim. inj. | same/similar duties | same/similar duties |
| R131 | 1 | 0 | Consent order | Consent order | not quoted | not quoted |
| R132 | 1 | 1 | Bench trial | Summary judgment | same/similar duties | same/similar duties |
| R137 | 0 | 0 | Prelim. inj. | Prelim. inj. | not quoted | not quoted |
| R140 | 0 | 0 | Bench trial | Bench trial | any capacity | any capacity |
| R142 | 0 | 0 | Plea in bar / evid. hrg | Plea in bar / evid. hrg | not quoted | not quoted |
| R147 | 1 | 1 | Bench trial | Bench trial | same/similar duties | same/similar duties |
| R149 | 0 | 0 | Rule 12(b)(6) | Rule 12(b)(6) | same/similar duties | same/similar duties |
| R150 | 0 | 0 | Bench trial | Bench trial | any capacity | any capacity |
| R153 | 1 | 1 | Demurrer | Demurrer | same/similar duties | same/similar duties |
| R155 | 1 | 1 | Prelim. inj. | Prelim. inj. | any capacity | any capacity |
| R156 | 0 | 0 | Prelim. inj. | Prelim. inj. | any capacity | any capacity |
| R162 | 0 | 0 | Bench trial | Bench trial | any capacity | any capacity |
| R164 | 1 | 1 | Summary judgment | Summary judgment | same/similar duties | same/similar duties |

## handover\_note\_RH.docx

[Open the file](inputs/handover_note_RH.docx) · Word document, 11 KB

Regina Hudson, June 26, 2026. For whoever picks this up while I am away.

I leave for the fellowship on July 1 and the place has no internet to speak of, so please do not wait for me. If the *Journal* says yes, or yes-but, somebody should feel free to take it over as first author. I will be happy with second. I will also be happy with whatever that person decides to say. I have been living with this draft for too long to see it.

**What is in the folder**

- *article_draft_v4.docx* is what I sent to the *Journal* in April.
- *HCNC_rulings_v7.xlsx* is the data. Version 7 is the last one. Earlier versions are gone. The tables in the draft were made from it with a pivot table on the outcome column.
- *HCNC_codebook_v3.docx* goes with it.
- *opinion_excerpts.pdf* has the twenty-four opinions that were too long or too odd for a one-line note. Jerry and Mei typed them up this winter.
- *double_coded_50.csv* is the reliability sample.

**How we got the rulings**

Jerry and Mei went through the civil files of twenty circuit courts between October 2023 and the following summer, and kept up with new ones after that. Federal rulings are from PACER. In the winter of 2023–24 we also wrote to members of the bar and asked for rulings we might have missed. Twenty-three came that way, mostly older ones, and mostly from lawyers who act for practices. Robert Ward in University Counsel’s office went through the files of Fall Line Medical Group, our faculty practice plan, and turned up four more. One or two people gave us things on conditions, and those are written down on the Sources sheet.

**Odds and ends**

- The full opinions are in the locked cabinet in my office. The excerpts and notes have always been enough for me.
- I paid for copies out of my own research account. There was no outside funding.
- I had meant to say something about the 2025 amendment and ran out of time.
- Brittany Morgan in the library can format footnotes if you are kind to her about the deadline.

Thank you, whoever you are. It is a good project and I am sorry to leave it.

Regina

## opinion\_excerpts.pdf

[Open the file](inputs/opinion_excerpts.pdf) · PDF, 92 KB

```
--- page 1 of 12 ---
HCNC opinion excerpts
1
Opinion excerpts, HCNC project
Typed from the file copies by J. Gonzalez and M. Miller, January to March 2026. These are the
rulings whose note in the Rulings sheet reads “See Excerpt.” Each excerpt is the part of the
opinion that deals with the covenant and the disposition. Facts, procedural history and string cites
are left out. Punctuation and emphasis follow the originals.
Excerpts are numbered in the order they were typed, not by date.
Excerpt 1  ·  R056
James River Dermatology Assocs., P.C. v. Brandt
Henrico Cir. Ct., CL16002874-00. September 14, 2017.
The Court heard evidence for a day and a half. It finds that Dr. Brandt’s agreement keeps him, for
twenty-four months, from practicing dermatology within ten miles of the one office where he
saw patients. That is the work he did and the place he did it. The practice showed that it had
introduced him to nearly all of the roughly 1,900 patients he treated. Taking function, territory
and duration together, the restraint is no wider than the practice needs, is not unduly harsh on Dr.
Brandt, and does not offend public policy in a county with eleven other dermatologists.
There remains the matter of relief. Dr. Brandt left on October 3, 2015. The twenty-four months
will have run in nineteen days. The agreement has no tolling clause and the Court will not supply
one. An injunction for nineteen days would serve no one. As to damages, the practice’s
accountant could not say which of the departed patients left because of Dr. Brandt and which left
when the practice stopped taking one of the large insurers the same winter. The Court cannot
guess.
Judgment is for the defendant on Count I. Mr. Ellery will prepare the order.
Excerpt 2  ·  R033
Blue Ridge Women's Health, PLLC v. Shelor
City of Roanoke Cir. Ct., CL15001190-00. May 20, 2016.
Count I asks for damages and an injunction under Paragraph 9, by which Ms. Shelor may not “be
employed by, own, or assist in any capacity” any provider of women’s health services within
twenty-five miles. Counsel for the practice was asked at trial whether Ms. Shelor could keep the
books for an obstetrician in Salem. He agreed that she could not. He was asked what harm that
would do the practice and had no answer. The burden is the employer’s, and it has not been
carried. Paragraph 9 is unenforceable and Count I is dismissed.
Count II is another matter. Paragraph 10 forbids Ms. Shelor for one year to solicit patients she
personally treated. It is a separate promise, separately numbered, and nothing about it is
excessive. The evidence is that she mailed 212 cards from her kitchen table the week she left,
using addresses from the practice’s system. Sixty-three patients followed.

--- page 2 of 12 ---
HCNC opinion excerpts
2
On Count II the Court finds for the plaintiff and awards $41,300, with interest from the date of
judgment. The plaintiff, having substantially prevailed, may submit its fee affidavit within
fourteen days.
Excerpt 3  ·  R068
Elizabeth River Urology, P.C. v. Hoang
E.D. Va. (Norfolk), 2:18-cv-00337. August 8, 2018.
A preliminary injunction requires a clear showing on each of the four Winter factors. The Court
takes the first two.
Likelihood of success. The covenant runs one year and fifteen miles and bars only “the practice
of urology.” Dr. Hoang is a urologist. Elizabeth River has put in declarations showing referral
relationships it built over two decades and handed to Dr. Hoang when he arrived. Dr. Hoang’s
only response on reasonableness is that twelve months is a long time. On this record the Court
finds that Elizabeth River is likely to prove the covenant reasonable and enforceable under
Virginia law, and likely to prove its breach.
Irreparable harm. Here the motion fails. Elizabeth River’s chief financial officer testified that
each lost patient is worth, on average, $1,140 a year and that he could “put a number on it to the
dollar” by the time of trial. Harm that can be so readily priced can be repaid. The company also
waited from February to June to ask for relief.
Because all four factors must be met, the motion for a preliminary injunction is DENIED. The
parties shall confer on an expedited trial date.
Excerpt 4  ·  R102
Three Notch'd Pediatrics, PLC v. Fitzhugh
Albemarle Cir. Ct., CL21000716-00. March 30, 2022.
Having heard the witnesses, I find the covenant to be a sensible one. It keeps Dr. Fitzhugh from
practicing general pediatrics for eighteen months within fifteen miles of the Crozet office. The
practice proved a real interest in its patient families, and the limits fit that interest. I hold that it is
valid and that Dr. Fitzhugh was bound by it.
I do not find that he broke it. The covenant says “fifteen miles,” and says nothing of driving
distance. The plaintiff’s exhibit 14 is a route map, and by road the new office in Waynesboro is
14.6 miles from a park-and-ride lot the plaintiff’s witness took as his starting point. Measured
from the door of the Crozet office, in a straight line, the surveyor called by the defense put the
new office at 17.2 miles. I accept the surveyor.
The practice drew its line and Dr. Fitzhugh stayed on the far side of it. Judgment for the
defendant. Each side will bear its own fees, since neither has asked me to read the fee clause
otherwise.

--- page 3 of 12 ---
HCNC opinion excerpts
3
Excerpt 5  ·  R107
Potomac Highlands Imaging, LLC v. Iqbal
E.D. Va. (Alexandria), 1:22-cv-00861. October 19, 2022.
Potomac Highlands moves to enjoin Dr. Iqbal on two grounds: breach of the noncompetition
covenant (Count I) and misappropriation under the Defend Trade Secrets Act (Count III).
Count I is not likely to succeed. Section 7(a) forbids Dr. Iqbal to “perform services of any kind,
in any capacity” for an imaging provider within thirty miles. Dr. Iqbal reads films. Section 7(a)
would stop him from selling advertising for a competitor or sitting on its charity board. Potomac
Highlands says that it would never enforce the clause that way, but the question is what the
clause says. The Court finds it likely overbroad and therefore likely unenforceable.
Count III is likely to succeed. The forensic report shows that on his last evening Dr. Iqbal copied
the company’s referral-source pricing workbook, all 41 tabs, to a personal drive. He does not
deny it.
The motion is GRANTED. Dr. Iqbal shall return and not use the files identified in Exhibit C, and
shall not for six months solicit the 38 referring practices whose pricing appears in them. Bond is
set at $50,000.
Excerpt 6  ·  R119
MedBridge Locums, Inc. v. Anand
W.D. Va. (Roanoke), 7:23-cv-00218. September 6, 2023.
MedBridge supplies nurse anesthetists to hospitals. Its contract with Mr. Anand provides that for
two years he will not “work for or provide services to, directly or indirectly, in any capacity
whatsoever,” any facility within fifty miles of any facility at which MedBridge has placed any
clinician. Mr. Anand moves to dismiss under Rule 12(b)(6).
The Court is aware that reasonableness usually turns on facts and that motions of this kind are
usually denied. There are limits. MedBridge was asked at argument to describe any evidence it
might offer that would justify keeping Mr. Anand from parking cars at a hospital where he has
never set foot. It said that discovery might turn something up. The clause has no limit as to what
work is barred and, since MedBridge has placed clinicians in 31 Virginia localities, hardly any as
to place. No set of facts consistent with the complaint would make this covenant reasonable. The
Court holds it unenforceable on its face.
Count I is DISMISSED WITH PREJUDICE. The claim for unreturned equipment (Count II)
may be pursued in the general district court, the amount being $812.

--- page 4 of 12 ---
HCNC opinion excerpts
4
Excerpt 7  ·  R124
Swift Creek Chiropractic, P.C. v. Dove
Chesterfield Cir. Ct., CL23003342-00. January 24, 2024.
Ms. Dove demurs to the complaint on the ground that the covenant is forbidden by Code §
40.1-28.7:8. The parties agree that on demurrer the Court takes as true the facts alleged and may
look at the agreement, which is attached.
The complaint itself pleads that Ms. Dove was hired as a medical assistant on February 14, 2022,
that she signed the covenant that day, and that she earned $17.50 an hour for a thirty-six-hour
week. The practice concedes in its brief that this is well under the average weekly wage of the
Commonwealth for every year in question. No fact remains to be found. The statute says that no
employer shall enter into, enforce, or threaten to enforce a covenant not to compete with a
low-wage employee. The practice did the first in 2022 and is attempting the second now.
The practice asks for leave to amend. It does not say what it would add. The demurrer is
SUSTAINED without leave and the case is dismissed. Ms. Dove’s request for attorney’s fees is
set for March 6 at 9:00.
Excerpt 8  ·  R111
Hampton Roads Hospitalists, PLLC v. Pettus
City of Norfolk Cir. Ct., CL22004105-00. May 11, 2023.
Both sides move for summary judgment on stipulated facts. Mr. Pettus came to work as a
phlebotomist in April 2018 and signed a one-page noncompetition form. In the spring of 2021
the plaintiff changed payroll companies and gave every hourly employee a new Employment
Agreement. Mr. Pettus signed his on March 15, 2021. Paragraph 1 states that it “supersedes and
replaces all prior agreements between the parties, which are of no further effect.” Paragraph 8 is a
covenant not to draw blood for a competitor within ten miles for one year. He left in June 2022,
when he was paid $18.10 an hour.
The plaintiff argues that Mr. Pettus has been under a covenant since 2018 and that the 2021 paper
merely carried it forward. The plaintiff wrote Paragraph 1 and is held to it. The 2018 form is
gone. The only covenant before the Court is one the parties entered into in March 2021, after the
effective date of Code § 40.1-28.7:8, with an employee whose weekly pay was below the
statutory figure. It cannot be enforced.
Summary judgment is granted to the defendant.

--- page 5 of 12 ---
HCNC opinion excerpts
5
Excerpt 9  ·  R128
Piedmont Cardiology Grp., P.C. v. Khoury
E.D. Va. (Richmond), 3:23-cv-00549. April 17, 2024.
The material facts are not in dispute. Piedmont Cardiology runs a twelve-month perfusion
training program. Ms. Khoury was accepted in September 2021, signed the program agreement
on September 13, and was paid $1,640 a week while she learned. She left in the eighth month for
a hospital in Norfolk. The agreement bars her for two years from working “in any capacity” for a
cardiac surgery provider within fifty miles.
Piedmont’s argument is that Ms. Khoury was not low-paid. That is true, and it does not help.
Section 40.1-28.7:8 defines “low-wage employee” first by earnings, but the definition goes on to
include interns, students, apprentices, and trainees employed, with or without pay, at a trade or
occupation in order to gain work or educational experience. For that group the amount of the
paycheck does not matter. Piedmont’s own brochure calls its participants “trainees” eleven times.
The covenant was entered into after the statute took effect and with a person the statute protects.
Piedmont may not enforce it. The Court does not reach Ms. Khoury’s other arguments. Her
motion for summary judgment is GRANTED.
Excerpt 10  ·  R132
Shenandoah Eye Physicians, P.C. v. Colavita
Loudoun Cir. Ct., CL23001508-00. August 21, 2024.
Mr. Colavita is an optician. He sold frames and lenses at the Leesburg office from November
2021 until last summer, under an agreement that he would not, for six months, work as a
dispensing optician within five miles.
He first says the covenant is void under Code § 40.1-28.7:8 because he was paid less than the
average weekly wage. His pay records do show weekly earnings below that figure. They also
show that he drew a base of $310 a week and that commissions on frames and lens upgrades
made up the rest, sixty-eight percent of what he earned in 2022 and seventy-one percent in 2023.
The statute excepts from “low-wage employee” any employee whose earnings are derived, in
whole or in predominant part, from sales commissions, incentives, or bonuses. He falls in the
exception, and the covenant must be judged by the ordinary rules.
By those rules it passes. It is limited to the job he held, to a short distance, and to half a year. The
practice proved that customers ask for him by name. Judgment for the plaintiff; the injunction
will run six months from today.

--- page 6 of 12 ---
HCNC opinion excerpts
6
Excerpt 11  ·  R092
Staunton River Rehab, Inc. v. Mayhew
City of Lynchburg Cir. Ct., CL20000933-00. April 28, 2021.
Ms. Mayhew worked as a physical therapist assistant at $24 an hour. The covenant she signed on
October 16, 2017 says that for two years she will not “accept employment with or render
assistance to” any rehabilitation provider within thirty miles of Lynchburg. The covenant was
signed in 2017, so neither side contends that Code § 40.1-28.7:8 reaches it.
The case is therefore decided on the common law. The company’s regional manager was candid.
Asked whether the clause would keep Ms. Mayhew from answering the telephone at a nursing
home with a therapy gym, she said, “Yes, I think it would.” Asked why the company needed that,
she said the form came from its lawyers in another state. A restraint on employment must be
justified by the one who wants it enforced, and “the form came that way” is no justification.
Because the clause reaches work that does not compete with anything Ms. Mayhew did for the
plaintiff, it is broader than necessary and the Court will not enforce it. Judgment for the
defendant.
Excerpt 12  ·  R072
Seven Pines ENT, PLLC v. Delacroix
Hanover Cir. Ct., CL17001466-00. November 2, 2018.
The question is whether a surgeon who came to this county with no patients, was given a full
schedule by the practice that hired him, and left four years later for a building across the road,
may be held to his promise not to practice otolaryngology within twelve miles for one year. I
think he may.
The restraint is confined to the specialty he practiced here. It leaves him free to teach, to consult,
to administer, and to operate anywhere beyond twelve miles. A covenant that asks a physician to
give up only what the practice gave him is not a restraint on his profession; it is the return of a
loan.
I have considered the public. Two other groups within the circle are taking new patients, and the
hospital’s witness said that call coverage would not suffer. I find the covenant reasonable in
function, in territory and in time, and I will enforce it by injunction for twelve months from the
date of the decree.
Excerpt 13  ·  R079
Bull Run Allergy & Asthma, P.C. v. Parekh
Fairfax Cir. Ct., CL19002231-00. May 16, 2019.
Bull Run asks that Mr. Parekh, a physician assistant, be enjoined until trial. The covenant
provides that for one year he will not be employed “in any capacity” by an allergy practice within
twenty miles.

--- page 7 of 12 ---
HCNC opinion excerpts
7
Mr. Parekh points to the words “in any capacity.” The Court has thought about them. At this
stage the evidence consists of two affidavits. Bull Run’s says that it has never hired a physician
assistant for anything but clinical work and knows of no competitor that has. If that is how the
trade works, the words may do no more than describe the only job there is. On the present limited
record the Court believes Bull Run is more likely than not to show that the covenant is
reasonable.
Four patients have already been moved to the new practice in the middle of immunotherapy, and
the Court is persuaded that this is harm of a kind that money does not mend. A temporary
injunction will enter upon a bond of $20,000. Nothing said here binds the Court at trial, where
Mr. Parekh will have the chance to test the affidavit by cross-examination.
Excerpt 14  ·  R089
Bull Run Allergy v. Parekh, PA-C
Fairfax Cir. Ct., CL-2019-2231. November 12, 2020.
This matter was tried on October 20 and 21, 2020. On May 16, 2019 the Court entered a
temporary injunction on affidavits. It has now heard the witnesses.
The affidavit said that physician assistants in allergy practices do only clinical work. That proved
not to be so. Dr. Lindgren, called by Bull Run, agreed on cross-examination that two competitors
employ physician assistants as research coordinators and one as a billing compliance officer. Mr.
Parekh was himself offered a research post in Manassas in 2019 and turned it down on advice of
counsel because of this covenant. Bull Run does no research. It could not say what it would have
lost.
The words “in any capacity” therefore mean what they say, and they bar Mr. Parekh from jobs in
which he could do Bull Run no competitive harm. The employer has not shown that so broad a
restraint is needed to protect its interests. The covenant is unenforceable. The temporary
injunction is dissolved, the complaint is dismissed, and Mr. Parekh may apply against the bond.
Excerpt 15  ·  R103
Goose Creek Orthodontics, PLC v. Trevino
Prince William Cir. Ct., CL21006620-00. June 23, 2022.
Dr. Trevino contends that her covenant is too broad because it would bar her from being
employed by a competing orthodontic practice “in any position.” The Court is not troubled by
this. Dr. Trevino is an orthodontist. She has an orthodontist’s license and an orthodontist’s
student loans. She is not going to take a job at a front desk, and Dr. Trevino offered no evidence
that she has ever wished to do so.
Courts should read contracts with common sense. Read with common sense this covenant keeps
an orthodontist from practicing orthodontics within fifteen miles for two years. Dr. Trevino did
not show that this is unreasonable. The practice spent a good deal to bring her here and to send

--- page 8 of 12 ---
HCNC opinion excerpts
8
patients to her chair.
The covenant is enforceable. Dr. Trevino is enjoined through June 30, 2024. The injunction is
stayed for thirty days so that patients in active treatment may be handed over in an orderly way,
and for such longer time as the Court of Appeals may direct.
Excerpt 16  ·  R117
Trevino v. Goose Creek Orthodontics, PLC
Ct. App. Va. (unpub.), Record No. 1093-22-4. July 18, 2023.
MEMORANDUM OPINION (not designated for publication). FROM THE CIRCUIT COURT
OF PRINCE WILLIAM COUNTY.
Dr. Trevino appeals a final order enforcing her covenant not to compete. Whether a covenant is
enforceable is a question of law that we review de novo.
The circuit court faulted Dr. Trevino for offering “no evidence” that she might take a non-clinical
job. That had matters the wrong way round. It was for the practice to prove that the restraint it
wrote was no greater than necessary. It wrote “any position.” The practice’s managing partner
acknowledged at trial that he could think of no reason to keep Dr. Trevino from a purely
administrative post. The circuit court’s answer, that no one supposed she would want one, does
not go to what the covenant forbids. We judge the restraint by its terms.
On this record the covenant is functionally overbroad and cannot be enforced. No further
evidence is needed, the practice having rested. We reverse the judgment, dissolve the injunction,
and enter final judgment for Dr. Trevino.
Reversed and final judgment.
Excerpt 17  ·  R005
First Landing Neurology, P.C. v. Okafor
City of Virginia Beach Cir. Ct., CL14002093-00. October 9, 2014.
Dr. Okafor demurs. He says that no court could uphold a covenant that forbids him to work “in
any capacity” for any neurology practice within twenty-five miles. The practice says that the
clause was bargained for and that he had a lawyer.
Both may be right, and neither point can be settled today. The Supreme Court of Virginia told us
last year that a covenant of this kind is not to be judged on demurrer, where the employer has had

… (the rest is in the original file)
```
