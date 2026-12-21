# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-13\_Sergio\_handover.eml

[Open the file](inputs/2026-03-13_Sergio_handover.eml) · email, 2 KB

```
From: Sergio Woods <sergio@sheyenneinstitute.org>
To: Noah Wood <noah@sheyenneinstitute.org>
Cc: Frances McCoy <frances@sheyenneinstitute.org>, Leilani Guerrero <leilani@sheyenneinstitute.org>
Date: Fri, 13 Mar 2026 14:38:00 -0500
Subject: Pay posting paper: where everything is

Noah,

Last day, so here is the pay posting paper in one place. I hope the reviewers are kind.

analysis_v3.py is the version behind the tables and the figure. It needs pandas, openpyxl and statsmodels, and it reads the three data files from whatever folder it sits in. I ran it again this morning and it gives the submitted numbers to the third decimal. The log is next to it. If you would rather work in something else, nothing in it is clever: every model is a regression with employer, occupation and quarter effects.

A few things you may want to know:

- Leilani's final files are the ones from 2 February. Nothing has changed since.
- I used two-digit occupation codes in the main models because I thought a reviewer would complain about thin cells with six. It makes no difference to the answer (Table 3).
- I looked at the follow-up calls only to see whether the ads tell the truth. They do, the correlation is .99, so I stopped there.
- I never got round to anything by quarter, or to the small Minnesota employers. They are all in the file.

The undertaking we send to employers is in the folder as well. Frances wrote it and knows it better than I do.

It has been a pleasure. I am on my own address from Monday and happy to be shouted at.

Sergio
```

## UMJER\_author\_guidelines\_2026.pdf

[Open the file](inputs/UMJER_author_guidelines_2026.pdf) · PDF, 39 KB

```
Upper Midwest Journal of Employment Research
Guidelines for authors. In force from January 2026. Questions to Ronald Perry, managing editor, 
office@umjer.org.
Scope and review
UMJER publishes research on employment, pay, recruitment and labor relations in the upper Midwest for 
readers who manage people and those who teach them. Review is double anonymous. The manuscript, 
the response to reviewers and any supplement must not name the authors or their institution or otherwise 
show who they are. Author details go in the submission system.
Length and exhibits
Research articles have a limit of 3,500 words, counted from the first word of the introduction to the last 
word of the conclusion. The abstract, tables, figures, notes to them, data statement and references are 
not counted.
An article may have up to four exhibits, tables and figures together. A figure with two panels is one 
exhibit. A table that has been divided into parts to get around the limit is not.
One online supplement is allowed, in Word, of no more than eight pages. It is reviewed but not copy-
edited. The article must make sense to a reader who never opens it.
Abstract
Structured, up to 200 words, under the headings Purpose, Design, Findings, Implications and Originality.
Implications for practice
Every article has a section with this title, of 150 to 300 words, addressed to managers. It counts toward 
the limit.
Reporting results
Give effects in units that a manager can use, with 95 percent confidence intervals. Give exact p values 
where you give them at all. Do not use asterisks.
Each table and figure should be understood without the text. State the sample, the model, how 
observations are weighted and how standard errors are computed.
Data statement
Every article ends with a short statement, before the references, that says where the data came from, 
what others can obtain and on what terms, and what cannot be shared and why. Authors are expected to 
make data and code available where they are free to do so.
References
APA style, seventh edition.
Revised manuscripts
Send a clean copy of the whole manuscript in Word, without tracked changes. Send a separate response, 
in Word, that gives each comment from the editor and reviewers and, beneath it, what was done and 
where it can be found.
```

## analysis\_v3.py

[Open the file](inputs/analysis_v3.py) · Python code, 3 KB

```
# analysis_v3.py
# Pay posting paper, tables and figure as submitted to UMJER on 5 Feb 2026
# S. Woods.  Run from the folder that holds the data files.
#   python analysis_v3.py > analysis_v3_log.txt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

post = pd.read_csv("postings_2024_2025.csv", parse_dates=["posted_date", "closed_date"])
emp = pd.read_excel("employers.xlsx")
fu = pd.read_csv("followup_starting_pay.csv", parse_dates=["call_date"])

df = post.merge(emp[["employer_id", "sector", "employees_mn", "employees_nd"]], on="employer_id", how="left")

# law applies at 30 or more Minnesota employees, from 1 Jan 2025
df["covered"] = (df.employees_mn >= 30) & (df.worksite_state == "MN")
df["after"] = (df.posted_date >= "2025-01-01").astype(int)
df["quarter"] = df.posted_date.dt.to_period("Q").astype(str)
df["soc2"] = df.soc_code.str[:2]

# hourly equivalent, 2,080 hours
hrs = np.where(df.pay_unit == "year", 2080, 1)
df["pay_mid"] = df[["pay_low", "pay_high"]].mean(axis=1) / hrs
df["log_pay"] = np.log(df.pay_mid)
df["disclosed"] = df.pay_low.notna().astype(int)

# sample: covered Minnesota postings against all North Dakota postings
s = df[df.covered | (df.worksite_state == "ND")].copy()
s["mn"] = s.covered.astype(int)
s["did"] = s.mn * s.after

print("Postings in file", len(df), " employers", df.employer_id.nunique())
print("Estimation sample", len(s), " employers", s.employer_id.nunique())

print("\nTABLE 1")
t1 = s.groupby(["mn", "after"]).agg(postings=("posting_id", "size"), employers=("employer_id", "nunique"),
                                   disclosed=("disclosed", "mean"), pay=("pay_mid", "mean"),
                                   full_time=("full_time", "mean"))
print(t1.round(3).to_string())


def run(y, data, occ="soc2", label=""):
    d = data[data[y].notna()]
    m = smf.ols(f"{y} ~ did + mn + C(employer_id) + C({occ}) + C(quarter)", data=d).fit(cov_type="HC1")
    b, se = m.params["did"], m.bse["did"]
    print(f"{label:<44}{y:<10} b={b:7.3f}  se={se:6.3f}  t={b/se:6.2f}  n={int(m.nobs)}")


print("\nTABLE 2")
run("disclosed", s, label="Pay shown in posting")
run("log_pay", s, label="Log advertised pay")

print("\nTABLE 3")
run("log_pay", s[s.full_time == 1], label="Full-time postings only")
run("log_pay", s[s.sector != "Food service and lodging"], label="Without food service and lodging")
run("log_pay", s, occ="soc_code", label="Six-digit occupation codes")

# follow-up calls: does the advertised figure match what the new hire was paid?
f = s.merge(fu, on="posting_id")
f["start"] = f.start_pay / np.where(f.start_pay_unit == "year", 2080, 1)
v = f[f.start.notna() & f.pay_mid.notna() & (f.pay_label == "Listed by employer")]
print("\nFOLLOW-UP CHECK")
print("pairs", len(v), " correlation", round(np.corrcoef(v.pay_mid, v.start)[0, 1], 3),
      " mean gap", round((v.pay_mid / v.start - 1).mean(), 3))

print("\nFIGURE 1  share of postings showing pay, by month")
fig = s.assign(month=s.posted_date.dt.to_period("M")).pivot_table(index="month", columns="mn", values="disclosed")
fig.columns = ["North Dakota", "Minnesota 30+"]
print(fig.round(3).to_string())
```

## analysis\_v3\_log.txt

[Open the file](inputs/analysis_v3_log.txt) · text, 2 KB

```
Postings in file 5821  employers 175
Estimation sample 5142  employers 142

TABLE 1
          postings  employers  disclosed     pay  full_time
mn after                                                   
0  0          1697        115      0.456  23.471      0.849
   1          1828        115      0.645  24.677      0.841
1  0           804         41      0.403  22.985      0.836
   1           813         41      0.905  27.724      0.844

TABLE 2
Pay shown in posting                        disclosed  b=  0.312  se= 0.026  t= 12.20  n=5142
Log advertised pay                          log_pay    b=  0.072  se= 0.015  t=  4.83  n=3013

TABLE 3
Full-time postings only                     log_pay    b=  0.074  se= 0.017  t=  4.48  n=2527
Without food service and lodging            log_pay    b=  0.079  se= 0.016  t=  4.95  n=2698
Six-digit occupation codes                  log_pay    b=  0.072  se= 0.011  t=  6.58  n=3013

FOLLOW-UP CHECK
pairs 1734  correlation 0.995  mean gap 0.012

FIGURE 1  share of postings showing pay, by month
         North Dakota  Minnesota 30+
month                               
2024-01         0.382          0.345
2024-02         0.369          0.297
2024-03         0.461          0.267
2024-04         0.482          0.412
2024-05         0.509          0.418
2024-06         0.443          0.522
2024-07         0.461          0.382
2024-08         0.482          0.362
2024-09         0.384          0.333
2024-10         0.496          0.404
2024-11         0.490          0.519
2024-12         0.519          0.600
2025-01         0.523          0.803
2025-02         0.493          0.796
2025-03         0.506          0.742
2025-04         0.602          0.931
2025-05         0.706          0.964
2025-06         0.714          0.957
2025-07         0.678          0.957
2025-08         0.708          0.938
2025-09         0.664          0.946
2025-10         0.731          0.920
2025-11         0.698          0.904
2025-12         0.726          0.939
```

## codebook.docx

[Open the file](inputs/codebook.docx) · Word document, 38 KB

#### Fargo–Moorhead job postings file: codebook

Leilani Guerrero, survey manager. Last updated 2 February 2026, after the final follow-up calls.

##### What is in the file

One row for each new posting recorded on ValleyJobs, Job Service or RiverWorks, for a worksite in Cass County, ND, or Clay County, MN, dated 1 January 2024 to 31 December 2025. Postings that appear on more than one board are kept once, under the board where we saw them first. Reposts within 30 days with the same title are treated as the same posting. Temporary agency postings with no named client are left out.

##### postings_2024_2025.csv

| **Field**                     | **Meaning**                                                                                                                                                                                                                                                                                                                                                |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| posting_id                    | Our number. Gaps are duplicates and out-of-area postings that were removed.                                                                                                                                                                                                                                                                                |
| posted_date, closed_date      | First and last day seen. closed_date is blank if the posting was still up when recording stopped on 30 January 2026, or if we missed it.                                                                                                                                                                                                                   |
| board                         | Where we saw it first.                                                                                                                                                                                                                                                                                                                                     |
| employer_id                   | Key to employers.xlsx.                                                                                                                                                                                                                                                                                                                                     |
| job_title                     | As posted, lightly cleaned.                                                                                                                                                                                                                                                                                                                                |
| soc_code                      | Six-digit occupation code, assigned by us from the title and description.                                                                                                                                                                                                                                                                                  |
| worksite_city, worksite_state | Where the job is done, not where the employer is based. “W Fargo” is West Fargo.                                                                                                                                                                                                                                                                           |
| full_time                     | 1 if 32 hours or more.                                                                                                                                                                                                                                                                                                                                     |
| pay_low, pay_high             | Low and high end of the pay shown, in the unit in pay_unit. pay_high is blank if a single rate is shown. Both are blank if no pay is shown.                                                                                                                                                                                                                |
| pay_unit                      | hour or year.                                                                                                                                                                                                                                                                                                                                              |
| pay_label                     | The words the board puts beside the pay. “Listed by employer” means the employer supplied the figure. “Site estimate” is a feature that ValleyJobs added on 14 April 2025: where the employer gives no pay, the site may show a range of its own, worked out from other advertisements for the same occupation. The other two boards have nothing like it. |

##### employers.xlsx

One row for each employer. employees_mn and employees_nd are headcounts at worksites in each state, all sites added together, at about the turn of 2024–25. They come from calls, web pages and directories and are good to within a few people. We looked again at everyone between 20 and 40 in Minnesota and are content that they are on the right side of 30. Sector is ours.

##### followup_starting_pay.csv

One row for each posting. We call about four weeks after the posting goes up, or by 30 January 2026 for the last ones. Calls are made for every posting, whether or not pay was shown.

| **Field**                 | **Meaning**                                                                                                                                                              |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| call_date, caller         | Date of the last attempt. LG Leilani Guerrero, SW Sergio Woods, MF Miguel Fox.                                                                                           |
| outcome                   | R: filled, starting pay given. NF: reached, job not filled. NR: not reached after three tries, or would not say this time. RF: employer does not take part in the calls. |
| start_pay, start_pay_unit | What the new person was paid to start, before any bonus. Rounded to 25 cents an hour or \$500 a year.                                                                    |

Anything from the calls is covered by our undertaking to employers (version 2). The callers’ notes are in a separate file.

## decision\_letter\_UMJER-2026-014.pdf

[Open the file](inputs/decision_letter_UMJER-2026-014.pdf) · PDF, 45 KB

```
--- page 1 of 3 ---
Upper Midwest Journal of Employment Research
Editorial office: editor@umjer.org
18 March 2026
Noah Wood
Sheyenne Institute of Work and Management
Fargo, North Dakota
Manuscript UMJER-2026-014: Does Pay Posting Raise Pay? Evidence from Two Banks of the Red 
River
Decision: major revision
Dear Professor Wood,
Thank you for sending this paper to us. Two reviewers have read it with care, and so have I. All three of 
us like the setting and the writing. I am inviting a revised version, which I will send back to both 
reviewers.
Let me say what I think the contribution is, since the reviewers come at it from different sides. That 
postings show pay after a law says they must is worth recording but will surprise nobody. That advertised 
pay rose by 7 percent is what will bring readers to the article, and I would like to see it in the title and at 
the front of the abstract. Please also make the section on implications for practice more direct. Our 
subscribers are mostly human resource managers and the people who teach them.
The reviewers disagree on one matter of substance. Reviewer 1 would remove the employers that operate 
on both sides of the river. Reviewer 2 would build the whole analysis on them. I do not have a firm view. 
Please decide, and tell us why.
Between them the reviewers ask for a good deal of new material. The limits in our author guidelines still 
apply to the revised version, and Ronald Perry, our managing editor, does hold people to them. Use the 
online supplement for whatever does not earn a place in the article.
Please reply to every numbered comment. Where you decide against a suggestion, say so and give the 
reason; reviewers take that better than silence. The response goes to both reviewers, so please leave out 
anything that shows who you are.
The revised version is due on Friday 17 April 2026. If it is accepted we would hope to run it in the 
September issue.
With good wishes,
Agnieszka Willis
Editor

--- page 2 of 3 ---
Reviewer 1
I enjoyed this paper. The setting is close to ideal, the writing is clear, and the main result, that advertised 
pay rose when employers had to show it, is convincing and matters for practice. My comments are meant 
to help the authors make a good case stronger.
1.1 The whole design depends on the two sides moving together before the law. The authors assert this 
and show one graph. Please estimate the effect quarter by quarter, with confidence intervals, so that 
readers can see whether there was anything going on before January 2025. Minnesota seems to start 
climbing a little early in Figure 1, and I would like to know whether that is a problem for the paper.
1.2 Fourteen employers appear on both sides. I find this untidy. An employer is either under the law or it 
is not. I would drop these 14 altogether and compare employers that are only in Minnesota with 
employers that are only in North Dakota.
1.3 The authors write that they know of no other change affecting Minnesota employers on 1 January 
2025. I am not sure that is right. Minnesota has been busy with employment legislation in recent years. 
Please check, say what else changed and when, and tell us whether it could explain any of your results.
1.4 The law does not reach employers with fewer than 30 people in Minnesota. The authors leave them 
out, but they are a gift. If the effects come from the law, we should see little or nothing among them. 
Please show this.
1.5 I have heard of employers elsewhere who comply by posting ranges so wide that they say nothing. 
Did that happen here? A sentence or two would do.
1.6 The implications for practice could say more about what an employer with sites in both states ought to 
do.
Reviewer 2
The question is a good one and the authors have collected useful data. The empirical work is not yet at the 
standard this journal should expect, and I set out below what would need to be done. I think the results 
will probably hold.
2.1 The standard errors are wrong. Postings from the same employer are not independent, and more 
fundamentally the law varies by state, not by posting. Standard errors must be clustered at the level at 
which treatment is assigned, which is the state. This is standard practice and I would not support 
publication without it.
2.2 The authors have a much better design available than the one they use. Fourteen employers post jobs 
on both sides of the river. With employer-by-quarter fixed effects, the same employer can be compared 
with itself in the same quarter, under the law and not under it. Everything about the employer is held 
constant. This should be the main specification, with the current one moved to an appendix.
2.3 The controls are thin. At a minimum the pay models should control for the width of the advertised 
range and for the number of days the posting stayed open. Both are in the data or can be built from it, and 
both are clearly related to pay.
2.4 An average across all sectors tells managers little. Please report the pay effects by sector. I would be 
particularly interested in health care, which does so much of the hiring in this area.
2.5 Every posting counts the same, so an employer that posts a great deal counts a great deal. Is the pay 
result driven by one or two large employers? Please show the pay estimates with the largest employer 
removed, next to those with it included.

--- page 3 of 3 ---
2.6 Please give the pay effect in dollars with a confidence interval, not only in logs. Asterisks are not a 
substitute.
```

## employers.xlsx

[Open the file](inputs/employers.xlsx) · Excel workbook, 12 KB

**Sheet: Employers**

| employer\_id | sector | employees\_mn | employees\_nd | headcount\_as\_of | headcount\_source | first\_posting | postings |
|---|---|---|---|---|---|---|---|
| E-101 | Construction and trades | 0 | 62 | Dec 2024 | Employer web page | 2024-01-09 | 38 |
| E-102 | Transportation and warehousing | 146 | 0 | Dec 2024 | Phone | 2024-02-16 | 19 |
| E-103 | Health care | 4 | 0 | Dec 2024 | State licence record | 2024-02-07 | 11 |
| E-104 | Education and public | 0 | 42 | Dec 2024 | Employer web page | 2024-02-15 | 15 |
| E-105 | Food service and lodging | 20 | 0 | Dec 2024 | Phone | 2024-07-22 | 6 |
| E-106 | Health care | 0 | 21 | Dec 2024 | Phone | 2024-01-30 | 7 |
| E-107 | Retail | 81 | 0 | Dec 2024 | State licence record | 2024-01-02 | 13 |
| E-108 | Professional services | 0 | 31 | Dec 2024 | Phone | 2024-10-08 | 7 |
| E-109 | Transportation and warehousing | 9 | 0 | Dec 2024 | Phone | 2024-01-26 | 17 |
| E-110 | Manufacturing | 10 | 0 | Dec 2024 | Employer web page | 2024-02-06 | 22 |
| E-111 | Manufacturing | 187 | 0 | Dec 2024 | Phone | 2024-01-23 | 47 |
| E-112 | Transportation and warehousing | 0 | 57 | Jan 2025 | Chamber directory | 2024-01-05 | 43 |
| E-113 | Food service and lodging | 0 | 79 | Jan 2025 | State licence record | 2024-02-26 | 17 |
| E-114 | Retail | 15 | 0 | Dec 2024 | Employer web page | 2024-01-03 | 30 |
| E-115 | Finance and insurance | 13 | 0 | Dec 2024 | Employer web page | 2024-01-17 | 25 |
| E-116 | Food service and lodging | 72 | 0 | Dec 2024 | Phone | 2024-02-05 | 10 |
| E-117 | Professional services | 86 | 131 | Dec 2024 | Employer web page | 2024-01-05 | 61 |
| E-118 | Transportation and warehousing | 12 | 0 | Dec 2024 | Phone | 2024-01-22 | 7 |
| E-120 | Manufacturing | 0 | 21 | Dec 2024 | Employer web page | 2024-02-27 | 36 |
| E-122 | Food service and lodging | 9 | 74 | Dec 2024 | Phone | 2024-01-11 | 40 |
| E-123 | Construction and trades | 25 | 0 | Dec 2024 | Phone | 2024-05-16 | 12 |
| E-124 | Retail | 14 | 57 | Dec 2024 | Phone | 2024-05-05 | 9 |
| E-125 | Professional services | 0 | 158 | Dec 2024 | Phone | 2024-05-06 | 12 |
| E-126 | Transportation and warehousing | 0 | 40 | Dec 2024 | State licence record | 2024-01-29 | 18 |
| E-127 | Manufacturing | 0 | 28 | Dec 2024 | State licence record | 2024-02-28 | 22 |
| E-128 | Construction and trades | 153 | 88 | Dec 2024 | Phone | 2024-01-10 | 95 |
| E-130 | Manufacturing | 0 | 75 | Jan 2025 | Chamber directory | 2024-04-07 | 13 |
| E-131 | Food service and lodging | 74 | 0 | Dec 2024 | State licence record | 2024-02-06 | 7 |
| E-133 | Retail | 0 | 182 | Dec 2024 | Chamber directory | 2024-05-02 | 17 |
| E-135 | Food service and lodging | 0 | 94 | Dec 2024 | Phone | 2024-02-27 | 10 |
| E-136 | Education and public | 133 | 0 | Jan 2025 | State licence record | 2024-03-24 | 10 |
| E-137 | Professional services | 0 | 56 | Dec 2024 | Phone | 2024-01-23 | 66 |
| E-138 | Manufacturing | 0 | 142 | Dec 2024 | Chamber directory | 2024-02-13 | 24 |
| E-139 | Retail | 21 | 89 | Dec 2024 | State licence record | 2024-02-14 | 34 |
| E-140 | Food service and lodging | 148 | 92 | Jan 2025 | Employer web page | 2024-01-16 | 85 |
| E-141 | Retail | 0 | 61 | Dec 2024 | State licence record | 2024-02-13 | 44 |
| E-142 | Manufacturing | 22 | 93 | Jan 2025 | Phone | 2024-01-08 | 11 |
| E-144 | Construction and trades | 0 | 83 | Jan 2025 | Chamber directory | 2024-01-09 | 26 |
| E-146 | Construction and trades | 0 | 26 | Dec 2024 | Employer web page | 2024-01-29 | 19 |
| E-149 | Professional services | 0 | 222 | Dec 2024 | Chamber directory | 2024-02-08 | 32 |
| E-150 | Retail | 0 | 56 | Dec 2024 | Phone | 2024-02-07 | 18 |
| E-151 | Transportation and warehousing | 110 | 164 | Dec 2024 | State licence record | 2024-01-13 | 40 |
| E-152 | Food service and lodging | 5 | 0 | Dec 2024 | Chamber directory | 2024-01-29 | 21 |
| E-153 | Food service and lodging | 0 | 19 | Jan 2025 | State licence record | 2024-05-10 | 10 |
| E-154 | Food service and lodging | 0 | 38 | Dec 2024 | Phone | 2024-02-12 | 11 |
| E-155 | Finance and insurance | 14 | 120 | Dec 2024 | Phone | 2024-01-24 | 57 |
| E-156 | Health care | 0 | 22 | Jan 2025 | Phone | 2024-01-03 | 38 |
| E-157 | Finance and insurance | 0 | 39 | Dec 2024 | Chamber directory | 2024-02-13 | 23 |
| E-158 | Construction and trades | 0 | 60 | Jan 2025 | State licence record | 2024-01-08 | 65 |
| E-159 | Construction and trades | 0 | 99 | Jan 2025 | Phone | 2024-01-05 | 59 |
| E-162 | Construction and trades | 158 | 0 | Dec 2024 | Phone | 2024-01-18 | 44 |
| E-166 | Manufacturing | 0 | 37 | Dec 2024 | State licence record | 2024-01-10 | 19 |
| E-167 | Manufacturing | 0 | 17 | Dec 2024 | Chamber directory | 2024-02-13 | 30 |
| E-168 | Construction and trades | 0 | 70 | Dec 2024 | State licence record | 2024-02-15 | 26 |
| E-169 | Transportation and warehousing | 0 | 75 | Dec 2024 | Phone | 2024-01-28 | 30 |
| E-170 | Health care | 0 | 27 | Jan 2025 | Phone | 2024-01-01 | 38 |
| E-171 | Professional services | 0 | 121 | Dec 2024 | Chamber directory | 2024-01-03 | 55 |
| E-174 | Retail | 0 | 76 | Dec 2024 | Phone | 2024-03-26 | 11 |
| E-175 | Manufacturing | 15 | 0 | Dec 2024 | Phone | 2024-03-27 | 9 |

… (116 more rows in the original file)

## followup\_callers\_notes.docx

[Open the file](inputs/followup_callers_notes.docx) · Word document, 39 KB

#### Follow-up calls: callers’ notes, 2024 to January 2026

Internal. Not to leave the Institute. Only calls where the caller wrote something down. Employer numbers as in employers.xlsx.

| **Date**   | **Employer** | **Caller** | **Note**                                                                                                                                                                                                                                                                    |
|------------|--------------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2024-02-06 | E-133        | MF         | Store manager happy to help. Will always say the pay on the phone, mostly forgets to put it in the ad.                                                                                                                                                                      |
| 2024-02-20 | E-149        | SW         | Asked us to stop calling. Marked RF.                                                                                                                                                                                                                                        |
| 2024-02-27 | E-101        | LG         | Pays union scale, so has no reason to hide it. Goes in the ad about half the time.                                                                                                                                                                                          |
| 2024-03-12 | E-188        | MF         | Leaves pay out for supervisors and maintenance because the floor would see it. Shows it more often for machine operators.                                                                                                                                                   |
| 2024-03-19 | E-222        | SW         | Electricians: “If I print what I pay a good one, my other good ones will be in here by lunch.”                                                                                                                                                                              |
| 2024-04-09 | E-190        | LG         | Two-person office does the hiring. Hard to reach before 10.                                                                                                                                                                                                                 |
| 2024-04-30 | E-260        | MF         | Separate recruiters for the two states. Call Moorhead first.                                                                                                                                                                                                                |
| 2024-05-14 | E-105        | SW         | RF. Owner does not discuss pay on the phone.                                                                                                                                                                                                                                |
| 2024-05-29 | E-251        | LG         | Commercial lenders often go up without pay. Tellers mostly with it.                                                                                                                                                                                                         |
| 2024-06-18 | E-123        | MF         | Four people in the office. Would rather get an email, but will answer.                                                                                                                                                                                                      |
| 2024-07-10 | E-181        | LG         | Annual increase 1 July, 3 percent, same as last year.                                                                                                                                                                                                                       |
| 2024-07-23 | E-113        | SW         | Server pay given without tips. Confirmed that is how they all report it.                                                                                                                                                                                                    |
| 2024-08-13 | E-285        | MF         | Jobs are sometimes filled from inside. We record those as filled, with the new rate.                                                                                                                                                                                        |
| 2024-09-04 | E-338        | LG         | Term starts, do not call in the last week of August.                                                                                                                                                                                                                        |
| 2024-09-24 | E-280        | MF         | Had heard about the posting law from the builders’ association. Will change the template over the winter.                                                                                                                                                                   |
| 2024-10-15 | E-237        | SW         | New HR lead. Wants a copy of the undertaking. Sent.                                                                                                                                                                                                                         |
| 2024-11-06 | E-311        | LG         | Payroll company sent them a new ad form with a pay box. Plans to use it for everything in the new year.                                                                                                                                                                     |
| 2024-11-19 | E-162        | MF         | Showing ranges from this month “to get the arguments over with before January.”                                                                                                                                                                                             |
| 2024-12-03 | E-197        | LG         | One applicant system for both plants. The new template has a pay range on it and will go to every job, Fargo included.                                                                                                                                                      |
| 2024-12-11 | E-257        | SW         | RF since the summer, confirmed.                                                                                                                                                                                                                                             |
| 2024-12-17 | E-178        | MF         | Nine employees. Knows the law does not reach them. No plans to change.                                                                                                                                                                                                      |
| 2025-01-14 | E-140        | LG         | Pay now on all ads, both sides. Head office did not want two versions.                                                                                                                                                                                                      |
| 2025-01-22 | E-117        | MF         | Minnesota jobs have ranges now. No rule for Fargo jobs; each recruiter decides.                                                                                                                                                                                             |
| 2025-02-04 | E-201        | SW         | Range posted is the whole grade. New people come in near the bottom of it.                                                                                                                                                                                                  |
| 2025-02-11 | E-151        | LG         | Same template for Moorhead and Fargo since New Year.                                                                                                                                                                                                                        |
| 2025-03-11 | E-235        | LG         | HR director. The whole wage scale moved on 1 Feb, clinical and support, about 9 or 10 percent. It is the second step of the agreement ratified in October 2023. Nothing to do with the posting law, she says; the date was fixed long before anyone in St. Paul had a bill. |
| 2025-03-18 | E-111        | MF         | Lifted welders 75 cents after seeing two ranges in other people’s ads. Only welders.                                                                                                                                                                                        |
| 2025-04-01 | E-251        | LG         | Ranges on everything now, Fargo branches too. Compliance wanted one rule.                                                                                                                                                                                                   |
| 2025-05-06 | E-128        | MF         | Keeps Fargo ads as they were. “North Dakota has not asked me to.”                                                                                                                                                                                                           |
| 2025-05-20 | E-154        | LG         | Says applicants quote Moorhead ads at him. Has not moved his rates.                                                                                                                                                                                                         |
| 2025-06-10 | E-183        | SW         | 26 people in Minnesota. Puts pay in some ads now, when she remembers. Not a policy.                                                                                                                                                                                         |
| 2025-06-11 | E-272        | SW         | Puzzled that ValleyJobs shows a range on their welder ad. They did not write it and it is too low.                                                                                                                                                                          |
| 2025-07-08 | E-181        | LG         | Annual increase 1 July, 3 percent again.                                                                                                                                                                                                                                    |
| 2025-07-15 | E-240        | MF         | Has had no complaints from current staff about the ranges, which surprised them.                                                                                                                                                                                            |
| 2025-08-12 | E-211        | LG         | Hard to reach all summer. Front desk says one posting form for all the properties.                                                                                                                                                                                          |
| 2025-09-09 | E-338        | SW         | Ranges come off the salary schedule, which is public anyway.                                                                                                                                                                                                                |
| 2025-09-30 | E-274        | MF         | Says ranges cut down on applicants who walk away at the offer. Has not changed what it pays.                                                                                                                                                                                |
| 2025-10-21 | E-124        | LG         | Posts pay in both states and did before the law. With 14 people in Moorhead she would not have to.                                                                                                                                                                          |
| 2025-11-18 | E-332        | SW         | Wage survey in the fall. Moving some jobs in 2026.                                                                                                                                                                                                                          |
| 2025-12-09 | E-112        | MF         | Driver pay is by the mile. Gave an hourly equivalent, same method as before.                                                                                                                                                                                                |
| 2026-01-20 | E-330        | LG         | Last round of calls. Thanked them for two years of answering the phone.                                                                                                                                                                                                     |

## followup\_starting\_pay.csv

[Open the file](inputs/followup_starting_pay.csv) · CSV table, 180 KB

| posting\_id | call\_date | caller | outcome | start\_pay | start\_pay\_unit |
|---|---|---|---|---|---|
| P010012 | 2024-01-30 | LG | NR |   |   |
| P010014 | 2024-01-29 | LG | NR |   |   |
| P010015 | 2024-01-30 | SW | R | 15.0 | hour |
| P010016 | 2024-01-31 | LG | NR |   |   |
| P010018 | 2024-01-30 | LG | R | 26.0 | hour |
| P010020 | 2024-01-30 | LG | NF |   |   |
| P010021 | 2024-01-31 | SW | R | 58000.0 | year |
| P010022 | 2024-01-31 | LG | NR |   |   |
| P010023 | 2024-02-01 | SW | NR |   |   |
| P010024 | 2024-02-01 | LG | R | 24.5 | hour |
| P010025 | 2024-01-30 | LG | R | 31.75 | hour |
| P010026 | 2024-02-01 | LG | RF |   |   |
| P010027 | 2024-02-01 | LG | R | 16.0 | hour |
| P010028 | 2024-02-02 | LG | NR |   |   |
| P010029 | 2024-02-02 | LG | R | 20.75 | hour |
| P010030 | 2024-02-02 | LG | R | 23.0 | hour |
| P010031 | 2024-01-31 | MF | RF |   |   |
| P010034 | 2024-02-01 | LG | R | 34.75 | hour |
| P010035 | 2024-01-31 | LG | R | 30.5 | hour |
| P010036 | 2024-02-02 | MF | R | 94000.0 | year |
| P010037 | 2024-02-02 | MF | RF |   |   |
| P010038 | 2024-01-31 | LG | R | 21.25 | hour |
| P010039 | 2024-02-02 | MF | NR |   |   |
| P010040 | 2024-02-01 | SW | RF |   |   |
| P010041 | 2024-02-01 | MF | NR |   |   |
| P010042 | 2024-02-05 | LG | NR |   |   |
| P010044 | 2024-02-01 | LG | R | 19.0 | hour |
| P010045 | 2024-02-02 | MF | RF |   |   |
| P010047 | 2024-02-05 | LG | R | 29.0 | hour |
| P010048 | 2024-02-01 | MF | R | 27.0 | hour |
| P010050 | 2024-02-05 | SW | R | 20.25 | hour |
| P010052 | 2024-02-02 | LG | NR |   |   |
| P010053 | 2024-02-02 | MF | R | 28.25 | hour |
| P010054 | 2024-02-05 | SW | R | 28.25 | hour |
| P010055 | 2024-02-05 | LG | R | 25.25 | hour |
| P010056 | 2024-02-02 | SW | NR |   |   |
| P010057 | 2024-02-05 | LG | NR |   |   |
| P010058 | 2024-02-05 | SW | RF |   |   |
| P010060 | 2024-02-06 | LG | R | 16.25 | hour |
| P010062 | 2024-02-06 | LG | R | 62500.0 | year |
| P010063 | 2024-02-07 | SW | R | 37.25 | hour |
| P010065 | 2024-02-06 | MF | NR |   |   |
| P010067 | 2024-02-07 | LG | RF |   |   |
| P010069 | 2024-02-07 | LG | NR |   |   |
| P010070 | 2024-02-06 | MF | R | 18.75 | hour |
| P010072 | 2024-02-06 | SW | R | 104000.0 | year |
| P010073 | 2024-02-06 | LG | NF |   |   |
| P010074 | 2024-02-07 | MF | NR |   |   |
| P010075 | 2024-02-06 | MF | R | 39.25 | hour |
| P010076 | 2024-02-06 | SW | R | 22.0 | hour |
| P010077 | 2024-02-07 | SW | R | 17.0 | hour |
| P010079 | 2024-02-06 | LG | NR |   |   |
| P010081 | 2024-02-07 | LG | R | 14.5 | hour |
| P010082 | 2024-02-07 | LG | NR |   |   |
| P010083 | 2024-02-06 | LG | R | 16.25 | hour |
| P010085 | 2024-02-07 | MF | R | 17.75 | hour |
| P010086 | 2024-02-07 | MF | NR |   |   |
| P010087 | 2024-02-07 | SW | NR |   |   |
| P010088 | 2024-02-08 | LG | R | 31.0 | hour |

… (5,762 more rows in the original file)

## followup\_undertaking\_to\_employers\_v2.pdf

[Open the file](inputs/followup_undertaking_to_employers_v2.pdf) · PDF, 46 KB

```
Sheyenne Institute of Work and Management
Follow-up calls on job postings: our undertaking to participating employers
Version 2, 4 December 2023. Sent to every employer before the first call.
What we ask
About four weeks after you advertise a job in Cass County or Clay County, one of our staff will call 
and ask whether the job has been filled and, if so, what the new person was paid to start. We ask 
this for every posting, whether or not you advertised the pay. You may decline any question or ask 
us to stop calling.
Who sees your answers
Your answers are stored under an employer number. Only staff and faculty of the Institute see the 
records or the notes that callers make. We do not give them to anyone else, including co-authors 
outside the Institute, funders, journals and their reviewers.
What we will publish
1. We publish the answers only as statistics about groups of employers.
2. We do not release any statistic unless every group behind it has at least ten employers in it 
and no single employer accounts for more than one quarter of the group. Where a statistic 
weights the records, the shares are worked out with those weights. Where a statistic compares 
groups or periods, each group in each period has to pass.
3. We do not release two or more statistics that, taken together, would let a reader work out the 
pay or the change in pay at one employer, for example by setting a figure that includes the 
employer beside one that leaves it out.
4. We do not make any statement outside the Institute about pay, or about how or when pay was 
set, at an individual employer if a person who knows the local market could tell which employer it 
is. This applies whether or not the employer is named, and it applies to letters and talks as well 
as to publications.
What this does not cover
What you put in a public advertisement is public. This undertaking covers what you tell us when we 
call.
How long we keep the records
Seven years from the date of the call. They are then destroyed.
Frances McCoy
Director
```

## manuscript\_UMJER-2026-014\_submitted.docx

[Open the file](inputs/manuscript_UMJER-2026-014_submitted.docx) · Word document, 111 KB

*Manuscript UMJER-2026-014. Author details removed for review.*

#### Abstract

**Purpose.** Several states now require employers to show pay in job postings. We ask whether Minnesota's 2025 law led employers to show pay, and whether pay rose as a result.

**Design.** We compare 5,142 job postings by 142 employers on the Minnesota and North Dakota sides of the Fargo–Moorhead labor market in 2024 and 2025, using a difference-in-differences design with employer, occupation and quarter fixed effects.

**Findings.** The law raised the share of covered postings that show pay by 31 percentage points. It also raised advertised pay by about 7 percent, or more than \$3,400 a year for a full-time worker.

**Implications.** Employers that come under a pay posting law should budget for higher starting pay. Posting laws appear to strengthen applicants' position even where they cost employers little to follow.

**Originality.** This is the first study of a pay posting law within a single labor market divided by a state line.

*Keywords:* pay transparency, job postings, recruitment, pay setting, Minnesota, North Dakota

#### Introduction

Ask a personnel manager what a job pays and, until recently, the usual answer was that it depends. Most job advertisements in the United States have said nothing about pay (Batra et al., 2023), and many employers have preferred it that way. Silence leaves room to bargain, keeps current staff from comparing, and keeps rivals guessing. A growing number of states have now decided that applicants should know the pay before they apply. Minnesota joined them on 1 January 2025.

Supporters of these laws make two promises. The first is plain: more postings will show pay. The second is bolder. If every employer's figure is on view, employers will have to compete on it, and pay will rise. The first promise can be checked by reading job boards. The second is harder, because the states that passed such laws differ from those that did not in many other ways, and because the laws arrived during an unusual period for wages.

This paper tests both promises in a place that is almost made for the purpose. Fargo, North Dakota, and Moorhead, Minnesota, face each other across the Red River of the North. They share a labor market, a newspaper, a bus system and, on a good day, a seven-minute commute. They do not share a legislature. Since January 2025 an employer with 30 or more workers in Moorhead has had to state a pay range in every job posting, while an employer across the bridge in Fargo has not. We collected every posting for a worksite in Cass County, North Dakota, or Clay County, Minnesota, on three local job boards during 2024 and 2025, and we compare the two sides before and after the law took effect.

We report two findings. First, the law did what it said. The share of postings that show pay rose by 31 percentage points more among covered Minnesota employers than among postings in North Dakota. Second, and of more consequence for employers, advertised pay rose as well. Covered employers advertised pay about 7 percent higher, relative to North Dakota, after the law than before it. The estimate is precise, it survives a range of checks, and it is large: for a full-time worker at the average advertised rate it is worth more than \$3,400 a year.

The paper adds to a young literature on pay transparency. Most of that literature concerns rules that let workers see what colleagues earn, and the results there are mixed. Transparency inside the firm can narrow gaps while holding average pay down (Baker et al., 2023; Bennedsen et al., 2022; Cullen & Pakzad-Hurson, 2023; Mas, 2017). Rules that act on job advertisements face outward, toward applicants and rivals, and may work differently (Cullen, 2024). The closest study to ours examines Colorado, where a similar rule took effect in 2021, and finds more postings with pay and higher posted pay (Arnold et al., 2022). We bring the question down to a single local labor market, where the comparison group lives across the street and the employers are of the size that readers of this journal advise.

#### Background and Hypotheses

##### The Minnesota Law

Minnesota Statutes section 181.173 was enacted in May 2024 and took effect on 1 January 2025. It applies to employers with 30 or more employees at one or more sites in Minnesota. Every posting for a job, whether placed by the employer or by a third party on its behalf, must state the starting salary range, or the fixed rate if there is no range, together with a general description of benefits and other compensation. The range must be set in good faith and may not be open ended; “\$18 and up” does not comply. The Department of Labor and Industry enforces the law. North Dakota has no equivalent and none was under active consideration during our study period.

The seven months between enactment and effect matter for the human resource function. Postings are often built from templates, and templates take time to change. Local employers were reminded of the coming deadline by their associations, by payroll vendors and by the job boards themselves.

##### Why Employers Stay Quiet, and What Happens When They Cannot

Pay is the most useful fact a job seeker can have and often the hardest to get. Stigler (1961) showed that when prices are costly to discover, sellers of the same thing can charge different prices and survive. Labor is no exception. In a survey of American workers, about a third had known exactly what their job would pay before their first interview, and about a third had bargained over the offer (Hall & Krueger, 2012). Where pay does appear in postings it draws different applicants, although job titles carry much of the same information (Marinescu & Wolthoff, 2020).

Employers who leave pay out give three reasons. They want room to fit the offer to the person. They do not want current employees to see that a newcomer may start above them, a concern with some basis, since learning that peers earn more lowers satisfaction (Card et al., 2012). And they do not want competitors to know. A posting law removes the choice. The first hypothesis is therefore simple.

> *Hypothesis 1. After the law takes effect, the share of postings that show pay rises among covered Minnesota employers relative to employers in North Dakota.*

The effect on pay itself is less obvious. An employer that must publish its rate may hold it down, because a raise for the newcomer is now a raise that everyone will ask for. This is the logic of models in which transparency strengthens the employer's hand in bargaining (Cullen & Pakzad-Hurson, 2023). But those models describe transparency among coworkers. When the audience is the applicant, the pressure should run the other way. A welder who can see four ranges on one screen will apply first to the highest. An employer whose range is at the bottom of the screen must raise it or wait. In a small market, with a handful of employers hiring for the same trade, the adjustment should be quick.

> *Hypothesis 2. After the law takes effect, pay rises among covered Minnesota employers relative to employers in North Dakota.*

#### Data and Method

##### Job Postings

The data were collected by a regional research institute that follows hiring in Fargo–Moorhead. Each weekday the institute records new postings on three job boards that between them carry most local vacancies. We use all postings dated 1 January 2024 to 31 December 2025 for a worksite in Cass County or Clay County: 5,821 postings by 175 employers. For each we have the posting and closing dates, the job title, a six-digit occupation code assigned by institute staff, the location of the worksite, whether the job is full time, and the low and high ends of any pay shown. Annual figures are converted to hourly at 2,080 hours. Advertised pay is the midpoint of the range, or the single rate where only one is given, and enters the models in logs.

A posting discloses pay if the employer states a figure or a range. Phrases such as “competitive” or “depends on experience” do not count.

The institute also records the number of people each employer has on each side of the river, from telephone calls, licence records and published directories. We use the Minnesota headcount to decide who is covered. Forty-one employers have 30 or more Minnesota employees, and 14 of these also have worksites in North Dakota.

Advertised pay is only useful if it is real. As a check we draw on a telephone follow-up in which institute staff called the employer about four weeks after each posting appeared and asked what the person hired had been paid to start. For the 1,734 postings where we have both a figure from the employer's advertisement and a figure from the call, the correlation between the midpoint of the advertised range and actual starting pay is .99, and the average gap is about 1 percent. Employers in this market pay what they say they will pay. We therefore treat advertised pay as a sound measure of pay.

##### Comparison Group and Estimation

The treated group is made up of postings for Minnesota worksites by employers with 30 or more Minnesota employees. The comparison group is every posting for a worksite in North Dakota. Minnesota postings by employers below the threshold are not covered by the law and are left out. This gives 5,142 postings by 142 employers. Table 1 describes them.

**Table 1**

*Postings in the Estimation Sample*

[TABLE]

*Note.* Mean advertised pay is over postings that show pay. Fourteen employers appear in both groups.

We estimate a difference-in-differences model. The outcome, either an indicator for whether the posting shows pay or the log of advertised pay, is regressed on an indicator for covered Minnesota postings, the interaction of that indicator with the period after 1 January 2025, and fixed effects for employer, two-digit occupation and calendar quarter. The coefficient on the interaction is the effect of the law. Employer effects mean that we compare each employer with itself over time, so fixed differences between a nursing home and a machine shop do not matter. Standard errors are robust to heteroskedasticity.

The design rests on the assumption that, without the law, the two sides of the river would have moved together (Angrist & Pischke, 2009). Comparing neighbors across a state line makes this more credible than comparing distant states (Dube et al., 2010). The two cities draw on the same workers, and any shock to local demand reaches both. We know of no other change affecting Minnesota employers on 1 January 2025.

#### Results

##### Did Employers Comply?

They did, and promptly. Figure 1 plots the share of postings that show pay in each month. Through most of 2024 the two sides were close, with North Dakota postings slightly more likely to show pay. In January 2025 the Minnesota line jumps from 60 percent to 80 percent, and by the spring it is above 93 percent. It stays above 90 percent for the rest of the year. The North Dakota line also drifts upward during 2025, which we take to be part of the national trend toward showing pay.

**Figure 1**

*Share of Postings That Show Pay, by Month*

(picture)

*Note.* Vertical line marks 1 January 2025.

The first row of Table 2 gives the estimate. The law raised the share of covered postings that show pay by 31 percentage points. Hypothesis 1 is supported.

**Table 2**

*Effect of the Law on Pay Disclosure and Advertised Pay*

| **Outcome**             | **Effect**  | **SE** | **t** | **Postings** |
|-------------------------|-------------|--------|-------|--------------|
| Posting shows pay (0/1) | 0.312\*\*\* | 0.026  | 12.20 | 5,142        |
| Log advertised pay      | 0.072\*\*\* | 0.015  | 4.83  | 3,013        |

*Note.* Each row is a separate regression with employer, two-digit occupation and quarter fixed effects. Robust standard errors. \*\*\* p \< .001.

##### Did Pay Rise?

The second row of Table 2 turns to advertised pay. Covered Minnesota postings advertised pay 7.2 log points higher after the law, relative to North Dakota. The t statistic is 4.8. Hypothesis 2 is supported.

The size of the effect deserves a moment. Average advertised pay for covered postings was \$22.99 an hour in 2024. An increase of 7.2 percent is about \$1.65 an hour, or \$3,440 over a full-time year. This is larger than most employers' annual merit budget, and larger than the increase in posted pay reported for Colorado (Arnold et al., 2022). We think the difference reflects the size of the market. In Denver an employer at the bottom of the range can hope that applicants will not notice. In Moorhead they will.

Table 3 reports three checks. The estimate barely changes when we keep only full-time jobs, when we drop food service and lodging, where tips complicate the meaning of advertised pay, or when we replace two-digit occupations with six-digit codes. In no case is it smaller than 7 percent.

**Table 3**

*Advertised Pay: Robustness Checks*

| **Sample or specification**      | **Effect**  | **SE** | **Postings** |
|----------------------------------|-------------|--------|--------------|
| Full-time postings only          | 0.074\*\*\* | 0.017  | 2,527        |
| Without food service and lodging | 0.079\*\*\* | 0.016  | 2,698        |
| Six-digit occupation codes       | 0.072\*\*\* | 0.011  | 3,013        |

*Note.* Specification otherwise as in the second row of Table 2. \*\*\* p \< .001.

#### Discussion

When Minnesota required employers to show pay, employers in Moorhead showed it, and the pay they showed went up. The second result is the one that will interest managers. It suggests that pay silence had been holding advertised pay down, and that once the silence was broken competition did the rest. The inward-facing transparency studied elsewhere may weaken workers' bargaining position; outward-facing transparency seems to strengthen it.

The finding also bears on the argument, often heard when these laws are debated, that posting rules are a paperwork burden with no benefit to workers. On our evidence they are worth several thousand dollars a year to a person starting a full-time job.

##### Implications for Practice

Three points follow for human resource managers. First, budget for it. An employer that comes under a posting law should expect starting pay to rise by something close to 7 percent as rivals' ranges come into view, and should plan for the pressure this will put on the pay of existing staff. Second, move first. Employers that raised their advertised rates early in 2025 had the pick of applicants while others were still revising templates. Third, employers in North Dakota should not assume that they are out of reach. They hire from the same pool, and applicants can read both sides of the screen.

##### Limitations

We study one metropolitan area and one year of experience with the law. The three job boards miss vacancies filled by word of mouth, which are common in construction and food service. We do not observe hours, benefits or turnover. Larger markets may respond differently, and the effect may fade or grow as employers become used to the rule.

#### Conclusion

Two cities, one river and one law gave us an unusually clear view of what happens when employers have to say what a job pays. Pay appeared in postings where it had been missing, and it was higher than before. For employers on the Minnesota side the lesson has already arrived. For those on the other bank, it may only be a matter of time.

#### References

Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.

Arnold, D., Quach, S., & Taska, B. (2022). *The impact of pay transparency in job postings on the labor market* \[Working paper\]. SSRN.

Baker, M., Halberstam, Y., Kroft, K., Mas, A., & Messacar, D. (2023). Pay transparency and the gender gap. *American Economic Journal: Applied Economics, 15*(2), 157–183.

Batra, H., Michaud, A., & Mongey, S. (2023). *Online job posts contain very little wage information* (Working Paper No. 31984). National Bureau of Economic Research.

Bennedsen, M., Simintzi, E., Tsoutsoura, M., & Wolfenzon, D. (2022). Do firms respond to gender pay gap transparency? *Journal of Finance, 77*(4), 2051–2091.

Card, D., Mas, A., Moretti, E., & Saez, E. (2012). Inequality at work: The effect of peer salaries on job satisfaction. *American Economic Review, 102*(6), 2981–3003.

Cullen, Z. B. (2024). Is pay transparency good? *Journal of Economic Perspectives, 38*(1), 153–180.

Cullen, Z. B., & Pakzad-Hurson, B. (2023). Equilibrium effects of pay transparency. *Econometrica, 91*(3), 765–802.

Dube, A., Lester, T. W., & Reich, M. (2010). Minimum wage effects across state borders: Estimates using contiguous counties. *Review of Economics and Statistics, 92*(4), 945–964.

Hall, R. E., & Krueger, A. B. (2012). Evidence on the incidence of wage posting, wage bargaining, and on-the-job search. *American Economic Journal: Macroeconomics, 4*(4), 56–67.

Marinescu, I., & Wolthoff, R. (2020). Opening the black box of the matching function: The power of words. *Journal of Labor Economics, 38*(2), 535–568.

Mas, A. (2017). Does transparency lead to pay compression? *Journal of Political Economy, 125*(5), 1683–1721.

Minnesota Statutes § 181.173 (2024). Salary ranges required in job postings.

Stigler, G. J. (1961). The economics of information. *Journal of Political Economy, 69*(3), 213–225.

## postings\_2024\_2025.csv

[Open the file](inputs/postings_2024_2025.csv) · CSV table, 624 KB

| posting\_id | posted\_date | closed\_date | board | employer\_id | job\_title | soc\_code | worksite\_city | worksite\_state | full\_time | pay\_low | pay\_high | pay\_unit | pay\_label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P010012 | 2024-01-01 | 2024-02-15 | Job Service | E-170 | Patient Access Representative | 43-4111 | Fargo | ND | 1 |   |   |   |   |
| P010014 | 2024-01-01 | 2024-01-22 | Job Service | E-211 | Line Cook | 35-2014 | Fargo | ND | 0 |   |   |   |   |
| P010015 | 2024-01-01 | 2024-02-13 | Job Service | E-237 | Line Cook | 35-2014 | Dilworth | MN | 0 |   |   |   |   |
| P010016 | 2024-01-01 | 2024-01-23 | ValleyJobs | E-260 | Retail Sales Associate | 41-2031 | West Fargo | ND | 0 | 11.5 | 15.0 | hour | Listed by employer |
| P010018 | 2024-01-01 | 2024-01-26 | RiverWorks | E-276 | Welder | 51-4121 | Fargo | ND | 0 |   |   |   |   |
| P010020 | 2024-01-02 | 2024-02-14 | ValleyJobs | E-107 | Cashier | 41-2011 | Moorhead | MN | 1 |   |   |   |   |
| P010021 | 2024-01-02 | 2024-02-06 | RiverWorks | E-235 | Radiologic Technologist | 29-2034 | Moorhead | MN | 1 |   |   |   |   |
| P010022 | 2024-01-02 | 2024-01-14 | Job Service | E-243 | Accountant | 13-2011 | Fargo | ND | 1 | 64000.0 | 80500.0 | year | Listed by employer |
| P010023 | 2024-01-02 | 2024-02-19 | Job Service | E-272 | CNC Operator | 51-9161 | Fargo | ND | 0 |   |   |   |   |
| P010024 | 2024-01-02 | 2024-02-20 | ValleyJobs | E-275 | CNC Operator | 51-9161 | Fargo | ND | 0 | 24.25 | 25.75 | hour | Listed by employer |
| P010025 | 2024-01-02 | 2024-01-12 | ValleyJobs | E-276 | Maintenance Technician I | 49-9071 | Fargo | ND | 1 |   |   |   |   |
| P010026 | 2024-01-03 | 2024-01-30 | Job Service | E-114 | Retail Sales Associate I | 41-2031 | Moorhead | MN | 1 | 13.75 | 18.0 | hour | Listed by employer |
| P010027 | 2024-01-03 | 2024-03-21 | ValleyJobs | E-156 | Medical Assistant | 31-9092 | Fargo | ND | 1 | 16.0 | 17.25 | hour | Listed by employer |
| P010028 | 2024-01-03 | 2024-01-14 | Job Service | E-171 | Office Manager | 43-1011 | W Fargo | ND | 1 |   |   |   |   |
| P010029 | 2024-01-03 | 2024-01-16 | ValleyJobs | E-197 | Shipping and Receiving Clerk | 43-5071 | West Fargo | ND | 1 |   |   |   |   |
| P010030 | 2024-01-03 | 2024-02-26 | RiverWorks | E-235 | Medical Assistant - Days | 31-9092 | Moorhead | MN | 1 | 21.5 | 24.0 | hour | Listed by employer |
| P010031 | 2024-01-03 | 2024-01-31 | RiverWorks | E-252 | Registered Nurse | 29-1141 | Moorhead | MN | 1 |   |   |   |   |
| P010034 | 2024-01-03 | 2024-01-12 | ValleyJobs | E-256 | Accountant | 13-2011 | Fargo | ND | 1 |   |   |   |   |
| P010035 | 2024-01-03 | 2024-01-05 | Job Service | E-269 | HVAC Technician I | 49-9021 | Fargo | ND | 1 |   |   |   |   |
| P010036 | 2024-01-03 | 2024-01-20 | Job Service | E-296 | Journeyman Electrician | 47-2111 | Fargo | ND | 1 |   |   |   |   |
| P010037 | 2024-01-03 | 2024-01-11 | ValleyJobs | E-310 | HVAC Technician | 49-9021 | Moorhead | MN | 0 |   |   |   |   |
| P010038 | 2024-01-03 | 2024-01-08 | RiverWorks | E-313 | Department Lead | 41-1011 | Moorhead | MN | 1 |   |   |   |   |
| P010039 | 2024-01-03 | 2024-02-21 | RiverWorks | E-325 | Maintenance Technician | 49-9071 | West Fargo | ND | 1 |   |   |   |   |
| P010040 | 2024-01-04 | 2024-01-23 | Job Service | E-203 | Line Cook | 35-2014 | Moorhead | MN | 1 | 14.5 | 15.25 | hour | Listed by employer |
| P010041 | 2024-01-04 | 2024-02-11 | RiverWorks | E-235 | Certified Nursing Assistant II | 31-1131 | Moorhead | MN | 0 | 18.25 | 22.5 | hour | Listed by employer |
| P010042 | 2024-01-04 | 2024-02-01 | RiverWorks | E-242 | Marketing Specialist | 13-1161 | Fargo | ND | 1 |   |   |   |   |
| P010044 | 2024-01-04 | 2024-02-04 | Job Service | E-251 | Bank Teller | 43-3071 | Fargo | ND | 0 | 17.5 | 20.75 | hour | Listed by employer |
| P010045 | 2024-01-04 | 2024-01-28 | Job Service | E-252 | Environmental Services Technician | 37-2012 | West Fargo | ND | 1 |   |   |   |   |
| P010047 | 2024-01-04 |   | Job Service | E-297 | HVAC Technician - Evenings | 49-9021 | West Fargo | ND | 1 | 29.75 |   | hour | Listed by employer |
| P010048 | 2024-01-04 | 2024-01-12 | Job Service | E-334 | CDL Driver | 53-3032 | West Fargo | ND | 1 |   |   |   |   |
| P010050 | 2024-01-05 | 2024-02-09 | ValleyJobs | E-112 | Warehouse Associate | 53-7065 | Fargo | ND | 1 | 18.25 | 23.25 | hour | Listed by employer |
| P010052 | 2024-01-05 | 2024-02-04 | Job Service | E-117 | Help Desk Technician | 15-1232 | Moorhead | MN | 1 |   |   |   |   |
| P010053 | 2024-01-05 | 2024-02-03 | ValleyJobs | E-159 | Equipment Operator | 47-2073 | Fargo | ND | 0 |   |   |   |   |
| P010054 | 2024-01-05 | 2024-02-04 | RiverWorks | E-177 | CDL Driver | 53-3032 | West Fargo | ND | 1 |   |   |   |   |
| P010055 | 2024-01-05 | 2024-01-12 | Job Service | E-206 | CNC Operator | 51-9161 | Fargo | ND | 1 |   |   |   |   |
| P010056 | 2024-01-05 | 2024-01-28 | ValleyJobs | E-215 | Dispatcher | 43-5032 | Dilworth | MN | 1 |   |   |   |   |
| P010057 | 2024-01-05 | 2024-01-14 | ValleyJobs | E-296 | Construction Laborer | 47-2061 | West Fargo | ND | 1 |   |   |   |   |
| P010058 | 2024-01-05 | 2024-01-20 | Job Service | E-310 | Construction Laborer | 47-2061 | Moorhead | MN | 1 |   |   |   |   |
| P010060 | 2024-01-08 | 2024-01-31 | ValleyJobs | E-107 | Cashier | 41-2011 | Moorhead | MN | 0 |   |   |   |   |
| P010062 | 2024-01-08 | 2024-01-31 | Job Service | E-142 | Production Supervisor - Evenings | 51-1011 | West Fargo | ND | 1 | 57000.0 | 72500.0 | year | Listed by employer |
| P010063 | 2024-01-08 | 2024-02-15 | ValleyJobs | E-158 | HVAC Technician - Days | 49-9021 | Horace | ND | 1 |   |   |   |   |
| P010065 | 2024-01-08 | 2024-02-03 | Job Service | E-158 | Construction Laborer | 47-2061 | Fargo | ND | 1 |   |   |   |   |
| P010067 | 2024-01-08 | 2024-02-21 | Job Service | E-221 | Welder | 51-4121 | West Fargo | ND | 1 | 27.0 | 32.25 | hour | Listed by employer |
| P010069 | 2024-01-08 | 2024-02-23 | Job Service | E-231 | Environmental Services Technician | 37-2012 | Fargo | ND | 1 | 16.5 |   | hour | Listed by employer |
| P010070 | 2024-01-08 | 2024-01-25 | Job Service | E-251 | Bank Teller | 43-3071 | Moorhead | MN | 1 |   |   |   |   |
| P010072 | 2024-01-08 | 2024-01-26 | Job Service | E-251 | Commercial Lender | 13-2072 | Fargo | ND | 1 |   |   |   |   |
| P010073 | 2024-01-08 | 2024-01-19 | Job Service | E-332 | Production Supervisor | 51-1011 | Moorhead | MN | 1 |   |   |   |   |
| P010074 | 2024-01-09 | 2024-01-17 | Job Service | E-101 | HVAC Technician | 49-9021 | Fargo | ND | 1 |   |   |   |   |
| P010075 | 2024-01-09 | 2024-02-04 | ValleyJobs | E-144 | Estimator | 13-1051 | Fargo | ND | 0 |   |   |   |   |
| P010076 | 2024-01-09 | 2024-02-02 | ValleyJobs | E-197 | Production Worker - Days | 51-9199 | Moorhead | MN | 1 | 20.75 | 24.25 | hour | Listed by employer |
| P010077 | 2024-01-09 | 2024-01-19 | Job Service | E-197 | Shipping and Receiving Clerk | 43-5071 | Dilworth | MN | 1 | 16.0 | 18.0 | hour | Listed by employer |
| P010079 | 2024-01-09 | 2024-01-27 | Job Service | E-208 | Help Desk Technician - Days | 15-1232 | Fargo | ND | 1 |   |   |   |   |
| P010081 | 2024-01-09 | 2024-01-14 | ValleyJobs | E-235 | Environmental Services Technician - Days | 37-2012 | Moorhead | MN | 1 | 13.25 | 16.5 | hour | Listed by employer |
| P010082 | 2024-01-09 | 2024-01-31 | Job Service | E-237 | Housekeeper | 37-2012 | West Fargo | ND | 1 | 16.75 | 19.25 | hour | Listed by employer |
| P010083 | 2024-01-09 | 2024-01-19 | ValleyJobs | E-312 | Stocker I | 53-7065 | Fargo | ND | 0 |   |   |   |   |
| P010085 | 2024-01-09 | 2024-02-06 | Job Service | E-312 | Department Lead | 41-1011 | West Fargo | ND | 1 |   |   |   |   |
| P010086 | 2024-01-10 | 2024-03-07 | RiverWorks | E-128 | Equipment Operator | 47-2073 | Fargo | ND | 1 |   |   |   |   |
| P010087 | 2024-01-10 | 2024-01-12 | Job Service | E-128 | Estimator - Evenings | 13-1051 | Moorhead | MN | 1 |   |   |   |   |
| P010088 | 2024-01-10 | 2024-03-23 | Job Service | E-166 | CNC Operator I | 51-9161 | W Fargo | ND | 1 |   |   |   |   |

… (5,762 more rows in the original file)
