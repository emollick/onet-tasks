# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Running\_Unopposed\_submitted\_2026-07-14.docx

[Open the file](inputs/Running_Unopposed_submitted_2026-07-14.docx) · Word document, 82 KB

*Research note. Manuscript prepared for anonymous review.*

#### Abstract

Special districts are the most numerous form of local government in the United States and the least studied as electoral institutions. Using an original record of 1,514 board seats in 104 special districts across eight eastern Oregon counties, we show that competition for these offices is rare. Between 2015 and 2025 only 18.4 percent of seats drew two or more candidates. Logit models show that open seats are more than three and a half times as likely to be contested as seats with an incumbent, that contestation rises with the number of registered voters, and that placing a district levy or bond on the same ballot draws candidates into board races. We conclude that rural special districts suffer a democratic deficit that fiscal measures can partly repair.

**Keywords:** special districts; local elections; uncontested seats; rural politics; Oregon

#### Introduction

In May of every odd-numbered year, voters across eastern Oregon receive a mailed ballot listing the boards that run their fire stations, cemeteries, clinics, swimming pools, libraries and water systems. For most of these offices the ballot offers one name. For some it offers none. The people elected, or appointed when nobody is elected, set property tax rates, hire fire chiefs and clinic administrators, and decide whether to ask voters for more money.

Special districts are the most numerous kind of local government in the country: the 2017 Census of Governments counted 38,542 of them, more than municipalities and townships combined (U.S. Census Bureau 2019). Scholars have asked why they are formed (Burns 1994), what overlapping jurisdictions do to taxes and spending (Berry 2009), and who turns out when elections are held off the November calendar (Anzia 2014; Hajnal and Lewis 2003). Much less is known about a prior question: whether the voters who do turn out have a choice to make.

This note asks how often special district board seats are contested and what distinguishes the contested from the uncontested. We answer with an original record of every board seat on the May ballot in 104 districts in eight eastern Oregon counties over six elections. Contestation is rare. It is more common where the seat is open, where the district is larger, and where the district has a money measure on the same ballot.

#### Why Board Seats Go Uncontested

Three expectations guide the analysis. The first concerns incumbency. Trounstine (2011) shows that incumbents in local office enjoy a real electoral advantage, and a would-be challenger who expects to lose has little reason to file. Where no sitting member files, that deterrent is gone. We expect open seats to be contested more often than seats in which a sitting member is running.

The second concerns scale. Oliver (2012) argues that the size of a jurisdiction shapes the character of its politics: in small places elections are often managerial affairs, settled by acquaintance and reputation and fought over little. The supply of candidates is also a matter of arithmetic. A cemetery district with two hundred registered voters must find three willing people, while a health district with ten thousand must find five. We expect contestation to rise with the number of registered voters.

The third concerns stakes. Board service is close to unpaid, and most boards do most of their work without public notice. A local option levy or a bond changes that. It puts the district in the voters’ pamphlet, gives residents a reason to form an opinion about the board, and brings people with strong views about taxes into district politics. We expect seats to be contested more often when the district has its own measure on the same ballot.

#### Setting, Data and Measures

Oregon holds regular elections for special district boards on the third Tuesday in May of odd-numbered years. Elections are nonpartisan and conducted entirely by mail. Members serve four-year staggered terms, and candidates in the districts studied here file for a numbered position, so that each seat is a separate race. Filing is inexpensive. A vacancy that arises in mid-term is filled by appointment until the next regular election, when the remainder of the term goes to the voters.

The data were collected from county clerks’ filing lists and certified abstracts for the May elections of 2015, 2017, 2019, 2021, 2023 and 2025 in Baker, Grant, Harney, Malheur, Morrow, Umatilla, Union and Wallowa counties. They cover all 104 districts in six classes that elected at least one board member in each of the six elections: rural fire protection, cemetery maintenance, domestic water and sanitary, park and recreation, health, and library districts. The unit of analysis is the seat. There are 1,514.

The dependent variable, *contested*, is coded 1 if two or more names were printed on the ballot for the position and 0 otherwise. *Open seat* is coded 1 if no sitting member filed for the position. *District size* is the number of active registered voters in the district at the election, entered as a base-2 logarithm so that its coefficient describes a doubling. *District measure* is coded 1 if the district had its own levy or bond on the same May ballot. Table 1 describes the variables.

Table 1. Descriptive statistics

| Variable          | N     | Mean    | SD      | Min | Max    |
|-------------------|-------|---------|---------|-----|--------|
| Contested         | 1,514 | 0.184   | 0.388   | 0   | 1      |
| Open seat         | 1,514 | 0.337   | 0.473   | 0   | 1      |
| District measure  | 1,514 | 0.130   | 0.337   | 0   | 1      |
| Registered voters | 1,495 | 1,887.7 | 2,368.8 | 81  | 12,956 |

Note: Unit of analysis is the board seat.

#### Results

Competition for special district boards in eastern Oregon is the exception. Across six elections, 279 of 1,514 seats (18.4 percent) had two or more candidates on the ballot. The remaining 81.6 percent were uncontested. Figure 1 shows the share contested in each election. It rose from 14.8 percent in 2015 to 22.1 percent in 2021 and had fallen back to 16.4 percent by 2025. At no point did it reach one seat in four.

(picture: Line chart of the percentage of seats contested at each May election, 2015 to 2025)

Figure 1. Share of seats contested by election year

Table 2 reports a logit model of contestation. All three expectations are supported. Open seats are more than three and a half times as likely to be contested as seats in which a sitting member is running (odds ratio 3.60, *p* \< .001). The raw figures point the same way: 29.2 percent of open seats were contested, against 12.9 percent of the rest. When sitting members step aside, others step forward.

District size matters as well. Each doubling of registered voters makes a contest 39 percent more likely (*p* \< .001). In districts with fewer than 500 registered voters, 10.4 percent of seats were contested. In districts with 5,000 or more, the figure was 36.5 percent.

Finally, money on the ballot brings candidates into board races. Seats are one and a half times as likely to be contested when the district has a levy or bond before the voters (*p* = .035). In the raw data, 27.4 percent of seats were contested when there was a district measure and 17.1 percent when there was not. Asking for money wakes up the electorate, and some of those who wake up run for the board. Differences among classes of district are small once size is taken into account, and none reaches conventional significance.

Table 2. Logit model of contested seats

|                          | Odds ratio | 95% CI         | p      |
|--------------------------|------------|----------------|--------|
| Open seat                | 3.60       | \[2.69, 4.81\] | \<.001 |
| Registered voters (log2) | 1.39       | \[1.23, 1.58\] | \<.001 |
| District measure         | 1.51       | \[1.03, 2.21\] | .035   |
| Cemetery                 | 0.63       | \[0.39, 1.02\] | .058   |
| Water and sanitary       | 0.86       | \[0.55, 1.34\] | .509   |
| Park and recreation      | 0.77       | \[0.45, 1.32\] | .345   |
| Health                   | 1.53       | \[0.91, 2.58\] | .111   |
| Library                  | 1.65       | \[0.98, 2.75\] | .058   |
| N                        | 1,495      |                |        |
| Log likelihood           | −625.4     |                |        |

Note: Dependent variable is 1 if two or more candidates were printed on the ballot. Rural fire protection is the reference class of district. Intercept not shown.

#### Discussion and Conclusion

Voters in eastern Oregon’s special districts seldom have a choice of board member. Four seats in five are uncontested, and the share has not changed much in a decade. A form of government that taxes property and delivers essential services is for the most part filled without competition. This is a democratic deficit, and it leaves boards unaccountable to the people who pay for them.

The results also suggest where the deficit might be narrowed. Because open seats attract competition, turnover is healthy for these boards, and term limits or a norm of stepping down after two terms would produce more contested races. Because fiscal measures draw candidates, districts that go to their voters for money more often can expect livelier board elections. Consolidating very small districts would raise contestation by enlarging the pool from which candidates come.

Two limits should be noted. The study covers one region of one state, and its findings may not travel to urban special districts or to states where districts vote in November. It also observes only who appears on the ballot. We do not know who was asked to run and declined, or how many sitting members stayed on because nobody else would. Those questions call for interviews with board members and district managers, which we hope to take up in later work.

#### References

Anzia, Sarah F. 2014. *Timing and Turnout: How Off-Cycle Elections Favor Organized Groups*. Chicago: University of Chicago Press.

Berry, Christopher R. 2009. *Imperfect Union: Representation and Taxation in Multilevel Governments*. New York: Cambridge University Press.

Burns, Nancy. 1994. *The Formation of American Local Governments: Private Values in Public Institutions*. New York: Oxford University Press.

Hajnal, Zoltan L., and Paul G. Lewis. 2003. “Municipal Institutions and Voter Turnout in Local Elections.” *Urban Affairs Review* 38 (5): 645–68.

Oliver, J. Eric. 2012. *Local Elections and the Politics of Small-Scale Democracy*. With Shang E. Ha and Zachary Callen. Princeton, NJ: Princeton University Press.

Trounstine, Jessica. 2011. “Evidence of a Local Incumbency Advantage.” *Legislative Studies Quarterly* 36 (2): 255–80.

U.S. Census Bureau. 2019. *2017 Census of Governments: Organization*. Washington, DC: U.S. Department of Commerce.

## WJLP-26-0143\_decision.eml

[Open the file](inputs/WJLP-26-0143_decision.eml) · email, 6 KB

```
From: Walter Holmes <editor@wjlocalpolitics.org>
To: Yolanda Warren <ywarren@elkhornridge.edu>
Cc: Tamika Daniels <tdaniels@elkhornridge.edu>, Julie Anderson <managing@wjlocalpolitics.org>
Date: Mon, 23 Nov 2026 10:42:00 -0800
Subject: WJLP-26-0143: decision on "Running Unopposed"

Manuscript: WJLP-26-0143
Title: Running Unopposed: Contestation in Special District Board Elections in
       Eastern Oregon, 2015-2025
Type: Research Note
Decision: Revise and resubmit
Revision due: January 29, 2027

Dear Dr. Warren and Dr. Daniels,

Two reviewers have now read your research note, and I have read it myself.
Both find the question worthwhile and the data valuable. Both also think the
analysis is not yet where it needs to be. I agree, and I invite you to revise
and resubmit.

The reviewers' comments are below in full. Three points matter most to my
decision: the standard errors (Reviewer 1, point 1), the causal reading of the
levy and bond result (Reviewer 1, point 5), and the treatment of seats with no
candidate at all (Reviewer 2, point 1). I do not expect you to do everything
the reviewers ask. Where you choose not to, tell us why.

Please send us two files:

  1. The revised manuscript, anonymous, clean (no tracked changes), in Word.
  2. A response to reviewers, also anonymous because it goes back to both of
     them. Answer every numbered point, and say where in the manuscript the
     change was made.

The revision has to stay within the length limit for a research note. Current
author guidelines apply. The revised version will go back to the same two
reviewers.

Sincerely,

Walter Holmes
Editor, Western Journal of Local Politics


----------------------------------------------------------------------
REVIEWER 1
----------------------------------------------------------------------

This note has a simple question and an unusually good dataset. Nobody has
counted these seats before, and I would like to see it in print. My concerns
are mainly about the model.

1. Standard errors. The same 104 districts appear in all six elections, most
of them with two or three seats each time. These are not 1,495 independent
observations. The measure variable does not even vary within a district in a
given year. Standard errors should be clustered by district. I would also want
to see election-year and county fixed effects, since Figure 1 shows movement
from year to year and county clerks surely differ in how they publicize
openings.

2. Odds ratios. The text reads an odds ratio of 3.60 as "more than three and a
half times as likely" and one of 1.39 as "39 percent more likely." Those are
ratios of odds, not of probabilities, and with a base rate near 18 percent the
gap is not trivial. Your own raw percentages show it. Please report average
marginal effects with standard errors in Table 2 and describe the results in
percentage points. The same phrase is in the abstract.

3. Table 1 has 1,514 seats and Table 2 has 1,495. What happened to the other
19?

4. The data section says the remainder of an unexpired term goes on the ballot
after a vacancy. Are those races in the data? If so, how many are there, and
do they behave differently? A two-year remainder is not the same prize as a
full term.

5. Causal language. "Draws candidates," "brings candidates into board races,"
"wakes up the electorate." A board in the middle of a fight over money may
both go out for a levy and attract challengers. Nothing here separates the two.
This should be recast whatever happens to the estimate once point 1 is dealt
with, and the advice in the conclusion that districts go to voters more often
should go.

6. Eight counties is a narrow base. Could the authors extend the data to the
rest of Oregon, or at least to a few counties west of the Cascades?

----------------------------------------------------------------------
REVIEWER 2
----------------------------------------------------------------------

I enjoyed this. I have served on a board like these, and the description rings
true. I have one large comment and several small ones.

1. "Uncontested" covers two quite different things: a seat with one name on the
ballot and a seat with no name at all. The first may mean that voters are
content. The second means that nobody would do the job. How many seats had no
candidate, in which kinds of districts, and who ends up in them? I suspect this
changes what you say about open seats in particular. "When sitting members step
aside, others step forward" may be true in some places and quite wrong in
others. I would like to see the no-candidate seats reported separately and the
model rerun without them.

2. The note ignores the existing work on uncontested seats, most of it on
Congress and the state legislatures (Wrighton and Squire 1997; Squire 2000). It
should also speak to Mullin (2009), which is the book on whether special
districts are a distinctive setting for local politics.

3. How are members counted who were appointed to fill a vacancy and then file?
Are they incumbents? They have not won anything yet.

4. Table 1 tells me very little. A table by class of district would be far more
useful. Likewise Figure 1 spends half a page on six numbers. I would rather see
how the probability of a contest changes with district size for open seats and
for seats with an incumbent.

5. "Democratic deficit" and "unaccountable" are asserted, not shown. The
evidence is about who files, not about how boards perform. Term limits and
consolidation also come out of nowhere. If very small districts cannot fill the
seats they have, term limits look like a poor idea.

6. It would be interesting to know the party registration and occupation of the
people who do run. Can that be added?
```

## WJLP\_author\_guidelines\_2026.pdf

[Open the file](inputs/WJLP_author_guidelines_2026.pdf) · PDF, 66 KB

```
--- page 1 of 2 ---
WJLP author guidelines, page 1
Western Journal of Local Politics
Guidelines for authors. In effect from January 1, 2026
1. Manuscript types and length
Type
Main text
Abstract
Tables and figures
Article
9,000 words
200 words
8 in total
Research note
3,000 words
150 words
4 in total
Review essay
5,000 words
150 words
2 in total
Figures are maximums. Main text includes notes. It does not include the abstract, tables, captions or
references. Appendices go online and do not count, but reviewers are not obliged to read them.
2. Anonymous review
Remove author names, affiliations, acknowledgments and funding from the manuscript and from file
properties. Refer to your own earlier work in the third person. The same applies to the response to reviewers.
3. Format
Word (.docx), 12-point serif type, double-spaced, one-inch margins, pages numbered. References and tables
may be single-spaced. Use footnotes sparingly. Place tables and figures in the text near the first mention.
Give up to five keywords.
Tables must be editable Word tables, not pictures. Number them, give each a title, and define in a note
anything the table alone does not make clear. Use horizontal rules only.
Figures are printed in black and white. Use grayscale, and separate series by line style or marker as well as
by shade. Resolution should be at least 300 dpi at printed size (maximum width 6 inches). Put the title in the
caption, not inside the image.
4. Reporting statistics
State the estimator, the number of observations, and how standard errors were computed, with the number of
clusters where they are clustered. Put standard errors in parentheses beneath or beside estimates. Mark
significance with no more than two levels (* p < .05, ** p < .01, two-tailed), or give exact p values.
For logit, probit and similar models, report quantities in the probability scale, such as average marginal
effects or predicted probabilities, in the main text. Coefficients may go in an appendix. Fixed effects need
not be listed but must be noted in the table. Show uncertainty for predicted quantities in figures.
Give percentages to one decimal place and estimates to three.
5. References
Author-date citations in the text, with a reference list in alphabetical order. Examples:
Anzia, Sarah F. 2014. Timing and Turnout: How Off-Cycle Elections Favor Organized Groups. Chicago:
University of Chicago Press.
Trounstine, Jessica. 2011. “Evidence of a Local Incumbency Advantage.” Legislative Studies Quarterly 36
(2): 255–80.

--- page 2 of 2 ---
WJLP author guidelines, page 2
6. Revised manuscripts
Send a clean copy without tracked changes or highlighting, together with a response to reviewers. In the
response, repeat or summarize each comment under its original number, reply beneath it, and name the
section, table or figure where the change appears. Answer the editor’s points and both reviewers in one file.
There is no word limit for the response, but three to five pages is usual for a research note.
7. Data and code
Authors of accepted quantitative papers deposit data and code before publication. Nothing needs to be
deposited at the review stage.
Questions: Julie Anderson, Managing Editor, managing@wjlocalpolitics.org
```

## Warren\_response\_notes.docx

[Open the file](inputs/Warren_response_notes.docx) · Word document, 38 KB

#### WJLP-26-0143: how we answer the reviewers

Y. Warren, December 4, 2026

##### Table 2

Three columns, all logit, all reported as average marginal effects with standard errors clustered by district.

- Column 1: the model we submitted, with clustered errors.

- Column 2: adds election-year and county fixed effects and the unexpired-term indicator. This is our main model and the one the text should lean on.

- Column 3: Column 2 without the seats that had no name on the ballot.

Use the discrete change from 0 to 1 for the yes/no variables and for class of district (rural fire stays the reference). For registered voters keep log base 2 and report the marginal effect of one unit, so it reads as a doubling. Average over the seats as observed, do not set the others at their means.

If the levy and bond result does not hold up, we say so plainly and it comes out of the abstract and the conclusion. I would rather publish the weaker version than defend the old one.

##### Table 1 and Figure 1

Table 1 becomes class of district by what was on the ballot: districts, seats, and the percentage of seats with no candidate, one candidate, and two or more, plus the percentage open and an all-districts row. What we lose from the old Table 1 can go in a sentence of text.

Figure 1 becomes the predicted probability of a contest by registered voters, one line for open seats and one for seats with a sitting member, from Column 2, with 95% intervals. 100 to 10,000 voters is a sensible range. The year-by-year figures can be a sentence.

##### Where we say no

- Rest of the state (R1, 6). We hand-collected these lists county by county, and it took most of two summers. We do not have other counties and will not have them by January. The claim of the paper is about this region. Say that, and make sure the limits paragraph does too.

- Party registration and occupation (R2, 6). The offices are nonpartisan and the filing lists we worked from do not show party. We recorded the number of names, not the names, so we cannot match anyone to the voter file. Good question for the interviews.

##### Other points

- Missing 19 (R1, 3). The clerks in Grant and Harney could not give us 2015 registration by district for seven districts. Those seats stay in the descriptive figures and drop out of the models.

- Appointed members (R2, 3). We count them as sitting members. They hold the seat and they file from it. Say so in the measures section. Give the contest rates for both kinds so the reviewer can see how close they are.

- Democratic deficit, term limits, consolidation (R2, 5). The reviewer is right. Take them out. The paper can say that voters seldom have a choice and that some boards cannot fill their seats, which is enough.

##### The three works Reviewer 2 wants

- Mullin, Megan. 2009. *Governing the Tap: Special District Governance and the New Local Politics of Water*. Cambridge, MA: MIT Press. Compares water policy under special districts and general-purpose governments. Her answer is conditional: whether specialized government makes a difference depends on how severe the problem is and on the institutions around it. Useful against treating all special districts as one thing.

- Squire, Peverill. 2000. “Uncontested Seats in State Legislative Elections.” *Legislative Studies Quarterly* 25 (1): 131–46. Compares states. Ties uncontested seats to features of the legislature itself, including professionalization, so what the office offers matters.

- Wrighton, J. Mark, and Peverill Squire. 1997. “Uncontested Seats and Electoral Competition for the U.S. House of Representatives over Time.” *Journal of Politics* 59 (2): 452–68. Long-run look at House seats that one major party left alone. Challengers stay out where their prospects are poor.

Both Squire papers are about partisan offices that people want. In ours there is no party to recruit anyone and hardly any pay, and that is the gap we fill. A short paragraph is enough.

## board\_seats\_2015\_2025.csv

[Open the file](inputs/board_seats_2015_2025.csv) · CSV table, 83 KB

| election\_date | year | county | district\_id | dtype | board\_size | position | unexpired | incumb | reg\_voters | own\_measure | n\_cands | outcome | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015-05-19 | 2015 | Baker | BAK-CM-01 | CM | 3 | 1 | 0 | E | 206 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-CM-01 | CM | 3 | 2 | 0 | E | 206 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-CM-02 | CM | 3 | 3 | 0 | E | 1444 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-CM-03 | CM | 3 | 1 | 0 | N | 2785 | 0 | 0 | V | write-in winner declined |
| 2015-05-19 | 2015 | Baker | BAK-CM-03 | CM | 3 | 2 | 0 | N | 2785 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-HD-01 | HD | 5 | 1 | 0 | N | 5190 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Baker | BAK-HD-01 | HD | 5 | 2 | 0 | E | 5190 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-HD-01 | HD | 5 | 3 | 0 | N | 5190 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-HD-02 | HD | 5 | 4 | 0 | E | 11366 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-HD-02 | HD | 5 | 5 | 0 | E | 11366 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-HD-02 | HD | 5 | 2 | 1 | A | 11366 | 0 | 2 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-01 | RF | 3 | 3 | 0 | E | 134 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-02 | RF | 5 | 1 | 0 | E | 1778 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-02 | RF | 5 | 2 | 0 | A | 1778 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-02 | RF | 5 | 3 | 0 | N | 1778 | 0 | 3 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-03 | RF | 3 | 3 | 0 | E | 213 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-04 | RF | 5 | 4 | 0 | N | 424 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-RF-04 | RF | 5 | 5 | 0 | E | 424 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-01 | WS | 5 | 4 | 0 | E | 344 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-01 | WS | 5 | 5 | 0 | N | 344 | 0 | 2 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-02 | WS | 5 | 4 | 0 | N | 453 | 0 | 0 | V |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-02 | WS | 5 | 5 | 0 | E | 453 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-03 | WS | 5 | 4 | 0 | E | 173 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-03 | WS | 5 | 5 | 0 | E | 173 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-04 | WS | 5 | 4 | 0 | N | 282 | 0 | 0 | V | write-in winner declined |
| 2015-05-19 | 2015 | Baker | BAK-WS-04 | WS | 5 | 5 | 0 | N | 282 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Baker | BAK-WS-04 | WS | 5 | 1 | 1 | N | 282 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Grant | GRA-CM-01 | CM | 3 | 1 | 0 | N | 1165 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Grant | GRA-CM-01 | CM | 3 | 2 | 0 | E | 1165 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-CM-02 | CM | 3 | 3 | 0 | E | 1900 | 0 | 2 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-CM-02 | CM | 3 | 1 | 1 | N | 1900 | 0 | 0 | V |   |
| 2015-05-19 | 2015 | Grant | GRA-CM-03 | CM | 3 | 3 | 0 | E | 1382 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-HD-01 | HD | 5 | 1 | 0 | E |   | 0 | 2 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-HD-01 | HD | 5 | 2 | 0 | N |   | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-HD-01 | HD | 5 | 3 | 0 | N |   | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-LB-01 | LB | 5 | 4 | 0 | A |   | 1 | 2 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-LB-01 | LB | 5 | 5 | 0 | E |   | 1 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-PR-01 | PR | 5 | 1 | 0 | E |   | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-PR-01 | PR | 5 | 2 | 0 | E |   | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-PR-01 | PR | 5 | 3 | 0 | N |   | 0 | 0 | V |   |
| 2015-05-19 | 2015 | Grant | GRA-PR-01 | PR | 5 | 4 | 1 | N |   | 0 | 2 | B | one cand withdrew after ballots printed |
| 2015-05-19 | 2015 | Grant | GRA-RF-01 | RF | 3 | 3 | 0 | N | 165 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-02 | RF | 5 | 4 | 0 | E | 709 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-02 | RF | 5 | 5 | 0 | N | 709 | 0 | 2 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-02 | RF | 5 | 2 | 1 | A | 709 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-03 | RF | 5 | 4 | 0 | E | 734 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-03 | RF | 5 | 5 | 0 | E | 734 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-04 | RF | 5 | 4 | 0 | E | 696 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-RF-04 | RF | 5 | 5 | 0 | N | 696 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Grant | GRA-WS-01 | WS | 5 | 1 | 0 | E | 147 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-WS-01 | WS | 5 | 2 | 0 | E | 147 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Grant | GRA-WS-01 | WS | 5 | 3 | 0 | A | 147 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Harney | HAR-CM-01 | CM | 3 | 3 | 0 | N | 233 | 0 | 0 | V |   |
| 2015-05-19 | 2015 | Harney | HAR-CM-01 | CM | 3 | 1 | 1 | N | 233 | 0 | 0 | W |   |
| 2015-05-19 | 2015 | Harney | HAR-HD-01 | HD | 5 | 4 | 0 | E | 4917 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Harney | HAR-HD-01 | HD | 5 | 5 | 0 | E | 4917 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Harney | HAR-LB-01 | LB | 5 | 1 | 0 | N | 5465 | 0 | 2 | B |   |
| 2015-05-19 | 2015 | Harney | HAR-LB-01 | LB | 5 | 2 | 0 | E | 5465 | 0 | 1 | B |   |
| 2015-05-19 | 2015 | Harney | HAR-LB-01 | LB | 5 | 3 | 0 | N | 5465 | 0 | 0 | W |   |

… (1,455 more rows in the original file)

## codebook.txt

[Open the file](inputs/codebook.txt) · text, 2 KB

```
SPECIAL DISTRICT BOARD SEATS, EASTERN OREGON, 2015-2025
Codebook for board_seats_2015_2025.csv
Rural Governance Project, Elkhorn Ridge College
Version 2.1   M. Washington   June 2026

ONE ROW = one board position on a May regular district election ballot.
1,514 rows, 104 districts, 8 counties, 6 elections.

SOURCES
County clerks' candidate filing lists and certified abstracts. Where the two
disagree the abstract is followed.

COVERAGE
Every rural fire, cemetery, domestic water/sanitary, park and recreation,
health and library district in the eight counties that had at least one board
position on the ballot in all six elections. School, ESD, community college,
port, soil and water and irrigation districts are not included.

VARIABLES
election_date  Date of the election
year           Election year
county         County. Multi-county districts are listed under the county
               with the most registered voters.
district_id    County - class - sequence number
dtype          Class of district
                 RF  rural fire protection
                 CM  cemetery maintenance
                 WS  domestic water and/or sanitary
                 PR  park and recreation
                 HD  health
                 LB  library
board_size     Seats on the board (3 or 5)
position       Position number
unexpired      1 = remainder of a term after a mid-term vacancy
               0 = regular four-year term
incumb         Who filed from the sitting board for this position
                 E  sitting member who had been elected to the seat
                 A  sitting member who had been appointed to fill a vacancy
                 N  no sitting member filed
reg_voters     Active registered voters in the district at the election.
               Blank = clerk could not supply the count (19 rows, 7 districts
               in Grant and Harney, 2015 only).
own_measure    1 = the district had its own levy or bond on the same ballot
n_cands        Names printed on the ballot for the position. Write-ins are not
               counted. A candidate who withdrew after printing is counted.
outcome        How the seat was filled
                 B  candidate printed on the ballot won
                 W  write-in won and accepted the seat
                 V  nobody elected or winner declined; board or county
                    appointed someone afterward
notes          Free text

CHANGES
2.1  2025 election added.
2.0  incumb split into E and A (was a single code).
1.2  n_cands recoded to printed names only.
```

## contest\_models.py

[Open the file](inputs/contest_models.py) · Python code, 2 KB

```
# contest_models.py
# Produces Table 1, Table 2 and Figure 1 of the submitted manuscript (July 2026)
# Needs pandas, numpy, statsmodels, matplotlib. Run from the folder holding the csv.

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt

d = pd.read_csv("board_seats_2015_2025.csv")

# ---- recodes ----
d["contested"] = (d.n_cands >= 2).astype(int)      # two or more printed names
d["open_seat"] = (d.incumb == "N").astype(int)     # no sitting member filed
d["log2_reg"] = np.log2(d.reg_voters)              # one unit = a doubling

# ---- Table 1: descriptives, all seats ----
cols = ["contested", "open_seat", "own_measure", "reg_voters"]
print(d[cols].agg(["count", "mean", "std", "min", "max"]).T.round(3))

# ---- Table 2: pooled logit, odds ratios, conventional SEs ----
f = ("contested ~ open_seat + log2_reg + own_measure"
     " + C(dtype, Treatment('RF'))")
m = smf.logit(f, data=d).fit(disp=0)               # rows without reg_voters drop out here
ci = np.exp(m.conf_int())
t2 = pd.DataFrame({"OR": np.exp(m.params), "lo": ci[0], "hi": ci[1], "p": m.pvalues})
print(t2.round(3))
print("N =", int(m.nobs), " logL =", round(m.llf, 1))

# ---- Figure 1: share contested by election year ----
s = d.groupby("year").contested.mean() * 100
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.plot(s.index, s.values, marker="o")
ax.set_xticks(s.index)
ax.set_ylim(0, 40)
ax.set_xlabel("May election")
ax.set_ylabel("Seats contested (%)")
fig.tight_layout()
fig.savefig("figure1.png", dpi=200)
```
