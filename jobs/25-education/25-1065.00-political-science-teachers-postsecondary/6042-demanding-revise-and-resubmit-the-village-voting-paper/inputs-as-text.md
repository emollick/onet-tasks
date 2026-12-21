# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_main\_models.py

[Open the file](inputs/01_main_models.py) · Python code, 2 KB

```
"""
01_main_models.py   A. Gardner, last run 28 May 2026
Village early voting and turnout: Table 1, Table 2 and Figure 1 in MS-26-0417.
Needs community_panel_v3.csv in the same folder.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("community_panel_v3.csv")
df["ever_site"] = df["first_site_year"].notna().astype(int)
assert len(df) == 140 * 9

# ---- Table 1 -------------------------------------------------------------
t1 = df.groupby("ever_site").agg(
    communities=("community_id", "nunique"),
    vap=("vap_est", "mean"),
    registered=("registered", "mean"),
    hub_miles=("hub_miles", "mean"),
    ballots=("ballots", "mean"),
    turnout=("turnout", "mean"),
)
print(t1.round(1).T, "\n")

# ---- Table 2: two-way fixed effects, robust (HC1) standard errors ---------
F = "turnout ~ site + C(community_id) + C(year)"

def show(label, res, n):
    print(f"{label:<28s} b = {res.params['site']:6.2f}   se = {res.bse['site']:.2f}   n = {n}")

m1 = smf.ols(F, data=df).fit(cov_type="HC1")
show("(1) baseline", m1, len(df))

no20 = df[df["year"] != 2020]
m2 = smf.ols(F, data=no20).fit(cov_type="HC1")
show("(2) without 2020", m2, len(no20))

m3 = smf.wls(F, data=df, weights=df["registered"]).fit(cov_type="HC1")
show("(3) weighted by registered", m3, len(df))

# ---- Figure 1 ------------------------------------------------------------
g = df.groupby(["year", "ever_site"])["turnout"].mean().unstack()
print("\n", g.round(1))
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.plot(g.index, g[0], "o-", color="0.55", label="Never had a site (100)")
ax.plot(g.index, g[1], "s-", color="black", label="Site opened 2016-2022 (40)")
ax.set_ylabel("Turnout (%)")
ax.set_ylim(25, 65)
ax.set_xticks(g.index)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
fig.savefig("figure1.png", dpi=200)
```

## 2026-09-22\_Myers\_voting-method\_file.eml

[Open the file](inputs/2026-09-22_Myers_voting-method_file.eml) · email, 2 KB

```
From: Elijah Myers <emyers@beringrimdata.org>
To: Ruth Pena <ruth.pena@tikahtnu.edu>, Aisha Gardner <aisha.gardner@tikahtnu.edu>
Cc: Sven Marshall <sven.marshall@tikahtnu.edu>
Date: Tue, 22 Sep 2026 15:47:10 -0800
Subject: Voting-method file for the village paper

Hi Ruth, hi Aisha,

Sorry this took three weeks. The file you asked for is on the shared drive
as voter_history_by_community.csv. One row per community per general
election, 2008 to 2024, with the number of registered voters credited with
voting by each method.

How it was made, so you don't have to ask:

- It comes from the statewide voter lists we buy after every general
  election, each one pulled 60 to 90 days after certification. We keep them
  all. So 2008 is from the list as it stood in early 2009, and people who
  have since moved away or died are still in there where they should be.
- Voters are counted in the community where they were registered at that
  election, wherever they actually cast the ballot. Someone from a village
  who voted early at the hub office is in the village's row.
- voted_early_in_person is early and absentee in person, at a village site
  or a hub office. voted_absentee_mail is by mail, fax or online delivery.
  Each voter is in one column only.
- Voter credit never matches the certified count to the ballot. We run about
  one percent under, all years, all districts.
- You'll find 146 communities, not your 140. The other six are the permanent
  by-mail precincts. Same codes as the panel and the site roster.

Schedule A applies as usual, so please keep it on the College server.

The review committee met last week and one of the members brought up the
word "disengaged" in the spring draft. I said I'd mention it. She was kind
about it but she did read the sentence aloud.

I'm out from Friday for moose and back at my desk on the 5th of October.

Elijah

Elijah Myers
Data Steward, Bering Rim Tribal Data Consortium
emyers@beringrimdata.org
```

## BRTDC-DUA-2025-09\_signed.pdf

[Open the file](inputs/BRTDC-DUA-2025-09_signed.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
BRTDC-DUA-2025-09
Page 1
BERING RIM TRIBAL DATA CONSORTIUM
Data Use Agreement BRTDC-DUA-2025-09
This agreement is between the Bering Rim Tribal Data Consortium (“the Consortium”), acting for its
member Tribes, and Tikahtnu College, Anchorage (“the College”), for the study “Village early voting
and participation” (“the Study”). It takes effect on 15 September 2025 and runs to 31 December 2028.
1. Purpose
1.1
The Consortium holds and assembles election records for communities in its region. It shares
them with the College so that the Study may be carried out and its results published, to the
benefit of member communities and of scholarship.
2. Data covered
2.1
“The Data” means every file the Consortium supplies to the College for the Study, at any time,
and anything made from such a file in which a single community forms a record.
3. People
3.1
Only the persons in Schedule A may see or use the Data. The Consortium may add a person at
the College’s request.
4. Security
4.1
The Data are kept on College servers, and are not sent by ordinary email outside the College and
the Consortium. They are destroyed within 60 days of the end of this agreement.
5. Identification and small groups
5.1
No community may be named in any release, or described so that a reader who knows the region
could tell which it is. The Consortium’s codes do not appear in a release.
5.2
No estimate, average, total or other statistic may be released for a group of fewer than five
communities. This covers figures as well as tables. The number of communities in a group may
be stated.
5.3
No count of voters below ten may be released.
5.4
No file in which a single community forms a record may be placed in any repository, open or
restricted, with codes or without. Program code and tables that meet 5.1 to 5.3 may be. Scholars
who wish to use the Data may apply to the Consortium’s Data Steward.
6. Review before release
6.1
A “release” is any manuscript, letter, talk, briefing or other communication of results from the
Data to anyone who is not listed in Schedule A or employed by the Consortium.
6.2
The College gives the Consortium the full text of each release no fewer than 45 calendar days
before it is made. The review committee may ask for changes under section 5, may correct errors
of fact, and may ask that a short statement of its own be printed. It does not approve or refuse
findings.

--- page 2 of 2 ---
BRTDC-DUA-2025-09
Page 2
6.3
A release that repeats results already reviewed needs no further review. A release that reports
any result not already reviewed does, and the 45 days begin again.
6.4
The Data Steward may agree in writing to a shorter period.
7. Ownership
7.1
The Data remain the property of the member Tribes. Nothing here transfers ownership to the
College or to a publisher.
For the Consortium
For Tikahtnu College
Elijah Myers, Data Steward
Ruth Pena, Principal Investigator
Signed 9 September 2025
Signed 11 September 2025
Schedule A. Persons who may use the Data
Ruth Pena, Vikram Le, Keisha Richards, Sven Marshall, Aisha Gardner (all of Tikahtnu College).
Schedule B. Record of releases reviewed
Release
Received
Review closed
Outcome
Manuscript, “Fewer Voices, Earlier,” version of
2 April 2026
2 April 2026
22 May 2026
No changes under s.5;
no statement
```

## MS-26-0417\_v1\_submitted.docx

[Open the file](inputs/MS-26-0417_v1_submitted.docx) · Word document, 110 KB

#### Abstract

Early voting is meant to make voting easier, and it is usually assumed to bring more people to the polls. We study the opening of early in-person voting sites in 40 remote Alaska communities between 2016 and 2022, set against 100 communities in the same four districts that never had one. Using precinct returns from nine general elections and a two-way fixed effects design, we find that opening a site lowers turnout by 7.4 percentage points. The estimate is precise and holds when 2020 is dropped and when communities are weighted by size. It arrives on top of a broader fall in rural turnout of 13 points since 2016. We argue that early voting dissolves Election Day as a shared village occasion and with it the social pressure that brings people out. Reformers should not expect convenience to substitute for community.

*Keywords:* early voting; voter turnout; rural politics; Alaska; election administration

#### Introduction

Few election reforms have had an easier passage than early voting. It costs little, it offends few, and the reasoning behind it seems close to self-evident: if voting is made less costly, more people will do it (Riker and Ordeshook 1968). The evidence has been less obliging. Early reviews found that convenience reforms had small effects at best (Gronke et al. 2008), and that they mainly retained people who were already inclined to vote (Berinsky 2005). Burden et al. (2014) went further, reporting that early voting adopted on its own was associated with *lower* turnout across the American states. Others, looking at the number of early-voting days in Ohio, find modest gains (Kaplan and Yuan 2020).

Nearly all of this work concerns places with roads. In such places an early-voting site is one more stop on an errand. In a village of 250 people off the road system, where the polling place is the school gym and most voters know the poll workers by name, an early-voting site is a different kind of thing. It may relieve a real burden, since weather, travel for work and medical trips to a hub town keep people from the polls on a given Tuesday in November. It may also take something away. If turning out is partly a social act, done because others are watching and because others are there (Gerber, Green, and Larimer 2008), then spreading the vote across two weeks may thin the crowd that made people come.

This note asks which of these effects wins. Between 2016 and 2022, early in-person voting sites opened in 40 small communities across four rural Alaska districts. We compare turnout in these communities, before and after their site opened, with turnout in 100 communities in the same districts that never had one. The answer is clear. After a site opens, turnout falls by 7.4 percentage points, about one voter in seven. The fall comes at once and does not fade.

We make two contributions. First, we show that the negative effect of early voting reported by Burden et al. (2014) for states appears, and is larger, in the kind of place where the social account of voting should matter most. Second, we document a steep general decline in rural Alaska turnout after 2016, which the opening of early-voting sites has deepened. Together the findings suggest that rural communities are becoming disengaged from state and federal elections, and that a reform meant to help has made matters worse.

#### Village voting and the early-voting sites

Alaska has no counties. General elections are run by a state Division of Elections, and outside the larger towns most communities are a precinct of their own, with one polling place. Any registered voter may vote early or absentee in person in the fifteen days before an election, but until recently doing so meant reaching a Division office or a designated official, usually in a hub town that most villages can reach only by air, by river or by snowmachine. In our data the median community is about 62 miles from the nearest hub.

From 2016 a partnership of state and tribal organizations began to open early in-person sites in the villages themselves. A site is modest: a trained local official, a lockable ballot bag and a table in the school, the tribal council office or the city building, open on posted days in the two weeks before the election. Sites opened in 22 communities for the 2016 general election, in 14 more for 2018 and in four more for 2022. All have stayed open. The timing of openings depended on when a local official could be recruited and trained, which we treat as unrelated to trends in turnout.

#### Why a site might lower turnout

The case that early voting raises turnout rests on cost. A voter who cannot be in the village on Election Day, or who faces a two-hour wait for a ride, is spared the trip. Moving the polls nearer or farther changes turnout in just the way this account predicts (Brady and McNulty 2011; Cantoni 2020), and conducting elections entirely by mail has been found to raise it somewhat in Washington (Gerber, Huber, and Hill 2013) and across three western states (Thompson et al. 2020).

The case that it lowers turnout rests on mobilization. People vote when they are asked, when they are watched and when voting is in the air (Rosenstone and Hansen 1993). Burden et al. (2014) argue that early voting drains the intensity of Election Day: campaigns spread their effort, news coverage thins and the stimulus of a common day is lost. Kousser and Mullin (2007) make a related point about precincts assigned to vote by mail in California, where turnout in general elections fell.

We expect the second force to be strong in small, remote communities. On Election Day the polling place is also a place to visit. There is often food. A person who has not voted by late afternoon is likely to be told so by a cousin. Little of this survives when a third of the voters have been and gone the week before. We therefore expect turnout to fall when a site opens, and to stay down.

#### Data and design

The unit of analysis is the community in a general election. Our panel has 140 communities in four districts and the nine general elections from 2008 to 2024, or 1,260 observations, with no gaps. Six communities designated as permanent by-mail precincts are left out because they have no polling place. Under the terms on which the data were shared with us, communities are identified by code only and districts are masked.

Turnout is the number of ballots counted in the community’s precinct, taken from the Division’s Statement of Votes Cast, as a percentage of registered voters. Registration is the count at the close of the rolls for each election. We also have an annual estimate of voting-age population, from the state demographer, and the distance from each community to its nearest hub. Table 1 shows that communities with and without sites are much alike in size and remoteness.

We estimate a two-way fixed effects model. The outcome is turnout in community *i* at election *t*. The regressor of interest is an indicator equal to one once a site is open in the community. Community fixed effects absorb anything about a village that does not change, and election fixed effects absorb anything about an election that all villages share. The coefficient on the indicator is the average change in turnout after a site opens, relative to communities without one at that time. We report heteroskedasticity-robust standard errors.

**Table 1. Communities with and without an early-voting site**

|                                     | **Never had a site** | **Site opened 2016–2022** |
|-------------------------------------|----------------------|---------------------------|
| Communities                         | 100                  | 40                        |
| Voting-age population (mean)        | 270                  | 273                       |
| Registered voters (mean)            | 261                  | 263                       |
| Miles to nearest hub (mean)         | 71                   | 72                        |
| Ballots counted per election (mean) | 124                  | 118                       |
| Turnout, all years (%)              | 47.7                 | 45.7                      |

*Note:* Means over all nine general elections, 2008–2024.

#### Results

Figure 1 plots mean turnout for the two groups. They move together until 2014, with the communities that would later get sites a little higher in most years. From 2016 the lines part. By 2018 the site communities are more than four points below the others, and they remain four to six points below through 2024.

(picture)

**Figure 1. Mean turnout by election, communities with and without an early-voting site**

Table 2 reports the estimates. In the baseline model, opening a site lowers turnout by 7.4 points, with a standard error of 0.7. Leaving out 2020, when the pandemic changed how people voted everywhere, gives 7.6 points. Weighting communities by registered voters gives 7.8. There is no specification in which the effect is smaller than seven points or comes near to losing statistical significance.

**Table 2. Effect of an early-voting site on turnout (percentage points)**

|                         | **(1) Baseline** | **(2) Without 2020** | **(3) Weighted** |
|-------------------------|------------------|----------------------|------------------|
| Early-voting site open  | −7.42            | −7.63                | −7.80            |
|                         | (0.69)           | (0.72)               | (0.72)           |
| Community fixed effects | Yes              | Yes                  | Yes              |
| Election fixed effects  | Yes              | Yes                  | Yes              |
| Observations            | 1,260            | 1,120                | 1,260            |
| Communities             | 140              | 140                  | 140              |

*Note:* Two-way fixed effects estimates. Heteroskedasticity-robust standard errors in parentheses. Column 3 weights by registered voters.

The site effect sits on top of a general decline. Averaged over all 140 communities, turnout was 53.0 percent in the five general elections from 2008 to 2016 and 39.8 percent in the four since, a fall of 13 points. No election after 2016 comes within eight points of any election before it. Rural Alaskans are voting less than they did, and where early-voting sites have opened they are voting less still.

#### Discussion

Early voting in village Alaska has not done what it was meant to do. Sites were opened to make voting easier, and fewer people voted. The size of the effect is sobering. The gain from mailing every voter a ballot in three western states is about two points (Thompson et al. 2020). The loss we find is more than three times as large.

We read this as support for the social account of turnout. If the cost of voting were all that mattered, a site a few minutes’ walk away could not reduce participation. Something of value must be lost when voting is spread over two weeks, and in a small community that something is likely to be Election Day itself. The result fits the argument of Burden et al. (2014) and suggests that their state-level estimates understate what happens where communities are small and ties are close.

There are limits to what we can say. Our measure is aggregate, so we cannot tell which voters stopped voting. We have no direct evidence on campaign activity or on what happens at polling places, and the social mechanism is therefore an interpretation and not a finding. Our communities are small, remote and mostly Alaska Native, and what holds for them may not hold elsewhere.

Even so, the practical lesson is plain. Reformers who want more rural participation should be slow to assume that convenience will deliver it. In disengaged communities, where turnout has already fallen a long way, the priority should be to rebuild Election Day and not to disperse it.

#### References

Berinsky, Adam J. 2005. “The Perverse Consequences of Electoral Reform in the United States.” *American Politics Research* 33 (4): 471–91.

Brady, Henry E., and John E. McNulty. 2011. “Turning Out to Vote: The Costs of Finding and Getting to the Polling Place.” *American Political Science Review* 105 (1): 115–34.

Burden, Barry C., David T. Canon, Kenneth R. Mayer, and Donald P. Moynihan. 2014. “Election Laws, Mobilization, and Turnout: The Unanticipated Consequences of Election Reform.” *American Journal of Political Science* 58 (1): 95–109.

Cantoni, Enrico. 2020. “A Precinct Too Far: Turnout and Voting Costs.” *American Economic Journal: Applied Economics* 12 (1): 61–85.

Gerber, Alan S., Donald P. Green, and Christopher W. Larimer. 2008. “Social Pressure and Voter Turnout: Evidence from a Large-Scale Field Experiment.” *American Political Science Review* 102 (1): 33–48.

Gerber, Alan S., Gregory A. Huber, and Seth J. Hill. 2013. “Identifying the Effect of All-Mail Elections on Turnout: Staggered Reform in the Evergreen State.” *Political Science Research and Methods* 1 (1): 91–116.

Gronke, Paul, Eva Galanes-Rosenbaum, Peter A. Miller, and Daniel Toffey. 2008. “Convenience Voting.” *Annual Review of Political Science* 11: 437–55.

Kaplan, Ethan, and Haishan Yuan. 2020. “Early Voting Laws, Voter Turnout, and Partisan Vote Composition: Evidence from Ohio.” *American Economic Journal: Applied Economics* 12 (1): 32–60.

Kousser, Thad, and Megan Mullin. 2007. “Does Voting by Mail Increase Participation? Using Matching to Analyze a Natural Experiment.” *Political Analysis* 15 (4): 428–45.

Riker, William H., and Peter C. Ordeshook. 1968. “A Theory of the Calculus of Voting.” *American Political Science Review* 62 (1): 25–42.

Rosenstone, Steven J., and John Mark Hansen. 1993. *Mobilization, Participation, and Democracy in America*. New York: Macmillan.

Thompson, Daniel M., Jennifer A. Wu, Jesse Yoder, and Andrew B. Hall. 2020. “Universal Vote-by-Mail Has No Impact on Partisan Turnout or Vote Share.” *Proceedings of the National Academy of Sciences* 117 (25): 14052–56.

## SLEQ\_author\_information\_2026.pdf

[Open the file](inputs/SLEQ_author_information_2026.pdf) · PDF, 41 KB

```
SLEQ information for authors, January 2026 (excerpt)
Page 1
State & Local Elections Quarterly
Information for authors, January 2026. Sections on Research Notes, revision and data.
4. Research Notes
4.1
A Research Note reports one result. The limit is 3,000 words, counting title, abstract, text, notes
and references. Tables and figures, with their titles and notes, do not count. Notes over the limit are
returned without review, at first submission and at every later stage.
4.2
The abstract may not exceed 150 words.
4.3
No more than four tables and figures in all.
4.4
An online supplement of up to eight pages may hold further estimates and data description. The
note must make sense without it. Reviewers are not obliged to read it.
4.5
References follow APSA author-date style. Only works cited in the text are listed.
5. Anonymous review
5.1
The manuscript and supplement must not identify the authors, their institution or their funders.
Acknowledgments go in the submission system.
7. Revised manuscripts
7.1
Submit a clean manuscript with changes accepted, and a letter that quotes or summarizes each
numbered point, gives the response, and says where in the manuscript the change was made.
7.2
The letter should run to no more than 2,500 words.
7.3
Revisions are due on the date given in the decision. The office will usually grant one extension of up
to 60 days if it is asked at least 14 days before that date. A revision that arrives late without one is
treated as a new submission.
9. Data and code
9.1
Every article and note with quantitative results must have a replication package in the SLEQ
Dataverse, holding the data and the code that produce each number, table and figure. The package
is submitted with the revised manuscript.
9.2
Authors who cannot share some or all of their data must ask for an exemption in the letter that
accompanies the revision. The request names the restriction and who imposes it, says what can
be deposited in place of the data, and explains how another scholar might apply for access.
Requests made after acceptance are not considered.
9.3
Each manuscript carries a short data availability statement before the references. It counts towards
the limit.
10. Language
10.1 Estimates are given with standard errors or confidence intervals. We discourage stars.
10.2 We follow the usual conventions on capitalization for Alaska Native, American Indian and
Indigenous peoples.
```

## SLEQ\_decision\_MS-26-0417.pdf

[Open the file](inputs/SLEQ_decision_MS-26-0417.pdf) · PDF, 69 KB

```
--- page 1 of 3 ---
SLEQ · MS-26-0417 · Confidential to the authors
Page 1
State & Local Elections Quarterly
Editorial office · editor@slequarterly.org
31 August 2026
MS-26-0417, “Fewer Voices, Earlier: Village Early-Voting Sites and the Decline of Turnout in Rural
Alaska”
Decision: revise and resubmit
Dear Professor Pena,
Three reviewers have now read your Research Note and their reports are below. All three think the
setting is valuable and the question worth asking. Reviewer 1 would publish it nearly as it stands.
Reviewer 2 has doubts about the estimation. Reviewer 3, who knows rural Alaska well, wants to see
more of the place and less of the theory. I am inviting a revision, which will go back to at least two of
them.
From my own reading:
E1
Reviewer 2’s points on estimation come first. I would not expect to accept the note until they are
settled.
E2
It has to stay a Research Note. The reviewers between them ask for a good deal more than the
limit allows, and I will leave it to you to decide what earns its place.
E3
Give readers outside Alaska a reason to care. One good paragraph on what this setting can teach
people who study other places would do it.
E4
Reviewers 1 and 3 differ on how hard to press the conclusion. I lean towards Reviewer 1. A note
that people remember says one thing and says it firmly.
Please answer each numbered point, mine included, in a letter that accompanies the revised manuscript.
Where you decide not to follow a suggestion, say so and say why. The revision is due by Monday 30
November 2026. Susan Scott, our managing editor, can help with anything to do with files, data or
dates (production@slequarterly.org).
With good wishes,
Regina Medina
Editor

--- page 2 of 3 ---
SLEQ · MS-26-0417 · Confidential to the authors
Page 2
Reviewer 1
This is a terrific note. The finding is counterintuitive, the estimates are large and steady across
specifications, and the setting is a gift. It extends Burden et al. (2014) to a place where their mechanism
ought to be strongest, and it finds just that. My comments are meant to help the authors claim what they
have earned.
1.1
The theory of Election Day as a social occasion is the best thing here and it is underdeveloped. I
would like a full section on it, perhaps two pages, with the demobilization mechanism spelled
out step by step.
1.2
The policy conclusion is too timid. If sites cost seven points of turnout, the authors should say
that states and their partners ought to stop funding them in communities like these.
1.3
Please report the effect separately for each group of communities by the year their site opened. I
am especially interested in the most recent openings, since they tell us most about what a new
site would do today.
1.4
The 13-point fall in rural turnout after 2016 is buried in one paragraph. It is an important finding
in its own right. Move it up, and say more about what it tells us about rural disengagement.
1.5
Percentage points are abstract. How many votes have the sites cost, in all, across the elections
studied? A single number in the abstract would be quoted widely.
Reviewer 2
The question is good, and I have no reason to doubt the data work. The estimation is out of date and
needs to be redone before I can judge the result.
2.1
Two-way fixed effects with staggered adoption is no longer acceptable as a main specification.
When effects differ across cohorts or over time the coefficient is a weighted average with
weights nobody would choose (Goodman-Bacon 2021). Please re-estimate with the group-time
approach of Callaway and Sant’Anna (2021), using never-treated communities as the
comparison group, and make that the headline estimate. The defaults in the usual software are
fine.
2.2
Robust standard errors are not enough with nine elections per community. Cluster by
community.
2.3
The model has no time-varying covariates. At the least, control for log registration and for the
share of a community’s ballots cast before Election Day. Together these would account for
differences in how far convenience voting had already caught on.
2.4
Show an event-study figure with every available lead and lag, and report a joint test that the leads
are zero. If the test passes, that settles the matter of parallel trends for me.
2.5
Registration is one possible denominator. Please show that the results hold with voting-age
population. I expect this to make little difference.

--- page 3 of 3 ---
SLEQ · MS-26-0417 · Confidential to the authors
Page 3
2.6
The elections of 2020 were unusual. The authors drop them in one column, which is welcome.
Please carry this through to the new estimator.
Reviewer 3
I have worked in several of the regions this note covers. I learned something from it, and I also found
myself wishing the authors would tell me more about the places and be more careful about how they
describe them.
3.1
Readers cannot picture 40 coded communities. Please add an appendix table that lists the
communities with sites by name, with their language group and the year the site opened.
3.2
How do people vote in these communities? The note never says. A table showing Election Day,
early, by-mail and question ballots, with and without sites, would take little room and would help
a great deal.
3.3
The note says almost nothing about how communities came to have a site. A sentence or two
would be enough.
3.4
“Disengaged” is the wrong word. It appears several times, and it puts the fault in the community.
Please look again at the framing throughout.
3.5
The account of Election Day in the village rings true to me, but no source is given for it. A few
quotations from poll workers or voters would bring it to life.
3.6
The authors cite nothing on Native American voting and voting rights. McCool, Olson, and
Robinson (2007) and Schroedel and Hart (2015) would be places to begin.
```

## codebook\_v3.txt

[Open the file](inputs/codebook_v3.txt) · text, 2 KB

```
CODEBOOK   community_panel_v3.csv
Village early voting and participation (BRTDC-DUA-2025-09)
A. Gardner / S. Marshall          last edited 3 March 2026

One row per community per general election.
140 communities x 9 elections (2008, 2010 ... 2024) = 1,260 rows. No missing values
except first_site_year, which is blank for communities that never had a site.

community_id      Consortium code, C101 to C268. Not in sequence: codes were also given
                  to places outside the study. Do not publish.
district          SD-1 to SD-4. Masked state house district. All years are on the 2024
                  boundaries, so a community stays in one district throughout.
year              General election year.
hub_miles         Straight-line miles to the nearest hub town with a Division office or
                  year-round designated official. Fixed over time.
vap_est           Voting-age population, state demographer's annual estimate for places,
                  July of the election year.
registered        Registered voters at close of rolls for that election, Division of
                  Elections, by precinct.
ballots           Ballots counted, from the community's precinct row in the Statement of
                  Votes Cast (SOVC).
turnout           100 * ballots / registered, two decimals.
site              1 if a village early-voting site was open for that election, else 0.
first_site_year   First general election with a site open (2016, 2018 or 2022).

Notes
- Each community in the panel is one precinct with one polling place.
- Six communities that are permanent absentee-by-mail precincts are not in the panel. They
  have a row in the SOVC but no polling place, and the row shows zero ballots.
- District-level lines from the same SOVC are in sovc_district_summary.xlsx. Checked:
  the 140 precinct rows add up to the "Precinct rows, subtotal" line in every district
  and year (AG, 3 March 2026).
- The site roster is the Consortium's own file and is documented on its second sheet.

Change log
v1  Nov 2025   first build, 2008-2022
v2  Jan 2026   2024 added
v3  Mar 2026   hub_miles recalculated; vap_est updated to the 2025 release
```

## community\_panel\_v3.csv

[Open the file](inputs/community_panel_v3.csv) · CSV table, 49 KB

| community\_id | district | year | hub\_miles | vap\_est | registered | ballots | turnout | site | first\_site\_year |
|---|---|---|---|---|---|---|---|---|---|
| C101 | SD-1 | 2008 | 83 | 333 | 277 | 176 | 63.54 | 0 |   |
| C101 | SD-1 | 2010 | 83 | 333 | 283 | 160 | 56.54 | 0 |   |
| C101 | SD-1 | 2012 | 83 | 337 | 286 | 167 | 58.39 | 0 |   |
| C101 | SD-1 | 2014 | 83 | 345 | 294 | 161 | 54.76 | 0 |   |
| C101 | SD-1 | 2016 | 83 | 344 | 291 | 169 | 58.08 | 0 |   |
| C101 | SD-1 | 2018 | 83 | 351 | 337 | 152 | 45.1 | 0 |   |
| C101 | SD-1 | 2020 | 83 | 350 | 343 | 138 | 40.23 | 0 |   |
| C101 | SD-1 | 2022 | 83 | 351 | 342 | 139 | 40.64 | 0 |   |
| C101 | SD-1 | 2024 | 83 | 363 | 356 | 155 | 43.54 | 0 |   |
| C102 | SD-4 | 2008 | 254 | 89 | 81 | 57 | 70.37 | 0 |   |
| C102 | SD-4 | 2010 | 254 | 89 | 80 | 37 | 46.25 | 0 |   |
| C102 | SD-4 | 2012 | 254 | 85 | 75 | 43 | 57.33 | 0 |   |
| C102 | SD-4 | 2014 | 254 | 85 | 77 | 53 | 68.83 | 0 |   |
| C102 | SD-4 | 2016 | 254 | 84 | 74 | 53 | 71.62 | 0 |   |
| C102 | SD-4 | 2018 | 254 | 82 | 80 | 54 | 67.5 | 0 |   |
| C102 | SD-4 | 2020 | 254 | 81 | 81 | 38 | 46.91 | 0 |   |
| C102 | SD-4 | 2022 | 254 | 81 | 80 | 36 | 45.0 | 0 |   |
| C102 | SD-4 | 2024 | 254 | 81 | 81 | 28 | 34.57 | 0 |   |
| C104 | SD-2 | 2008 | 96 | 206 | 189 | 100 | 52.91 | 0 |   |
| C104 | SD-2 | 2010 | 96 | 209 | 195 | 81 | 41.54 | 0 |   |
| C104 | SD-2 | 2012 | 96 | 210 | 196 | 98 | 50.0 | 0 |   |
| C104 | SD-2 | 2014 | 96 | 212 | 193 | 90 | 46.63 | 0 |   |
| C104 | SD-2 | 2016 | 96 | 212 | 198 | 92 | 46.46 | 0 |   |
| C104 | SD-2 | 2018 | 96 | 213 | 226 | 71 | 31.42 | 0 |   |
| C104 | SD-2 | 2020 | 96 | 216 | 228 | 57 | 25.0 | 0 |   |
| C104 | SD-2 | 2022 | 96 | 215 | 232 | 65 | 28.02 | 0 |   |
| C104 | SD-2 | 2024 | 96 | 215 | 229 | 79 | 34.5 | 0 |   |
| C107 | SD-1 | 2008 | 50 | 319 | 299 | 178 | 59.53 | 0 |   |
| C107 | SD-1 | 2010 | 50 | 319 | 295 | 183 | 62.03 | 0 |   |
| C107 | SD-1 | 2012 | 50 | 318 | 298 | 221 | 74.16 | 0 |   |
| C107 | SD-1 | 2014 | 50 | 311 | 285 | 183 | 64.21 | 0 |   |
| C107 | SD-1 | 2016 | 50 | 307 | 283 | 198 | 69.96 | 0 |   |
| C107 | SD-1 | 2018 | 50 | 307 | 310 | 156 | 50.32 | 0 |   |
| C107 | SD-1 | 2020 | 50 | 300 | 312 | 138 | 44.23 | 0 |   |
| C107 | SD-1 | 2022 | 50 | 304 | 321 | 143 | 44.55 | 0 |   |
| C107 | SD-1 | 2024 | 50 | 292 | 305 | 136 | 44.59 | 0 |   |
| C108 | SD-3 | 2008 | 14 | 191 | 166 | 103 | 62.05 | 0 |   |
| C108 | SD-3 | 2010 | 14 | 191 | 167 | 91 | 54.49 | 0 |   |
| C108 | SD-3 | 2012 | 14 | 193 | 168 | 81 | 48.21 | 0 |   |
| C108 | SD-3 | 2014 | 14 | 196 | 170 | 93 | 54.71 | 0 |   |
| C108 | SD-3 | 2016 | 14 | 199 | 170 | 104 | 61.18 | 0 |   |
| C108 | SD-3 | 2018 | 14 | 199 | 179 | 96 | 53.63 | 0 |   |
| C108 | SD-3 | 2020 | 14 | 202 | 190 | 67 | 35.26 | 0 |   |
| C108 | SD-3 | 2022 | 14 | 204 | 190 | 78 | 41.05 | 0 |   |
| C108 | SD-3 | 2024 | 14 | 206 | 194 | 99 | 51.03 | 0 |   |
| C109 | SD-4 | 2008 | 59 | 148 | 133 | 74 | 55.64 | 0 | 2018 |
| C109 | SD-4 | 2010 | 59 | 153 | 135 | 61 | 45.19 | 0 | 2018 |
| C109 | SD-4 | 2012 | 59 | 156 | 137 | 75 | 54.74 | 0 | 2018 |
| C109 | SD-4 | 2014 | 59 | 158 | 139 | 77 | 55.4 | 0 | 2018 |
| C109 | SD-4 | 2016 | 59 | 163 | 144 | 77 | 53.47 | 0 | 2018 |
| C109 | SD-4 | 2018 | 59 | 164 | 169 | 55 | 32.54 | 1 | 2018 |
| C109 | SD-4 | 2020 | 59 | 171 | 177 | 45 | 25.42 | 1 | 2018 |
| C109 | SD-4 | 2022 | 59 | 172 | 180 | 62 | 34.44 | 1 | 2018 |
| C109 | SD-4 | 2024 | 59 | 176 | 183 | 70 | 38.25 | 1 | 2018 |
| C110 | SD-3 | 2008 | 67 | 151 | 133 | 90 | 67.67 | 0 |   |
| C110 | SD-3 | 2010 | 67 | 156 | 139 | 66 | 47.48 | 0 |   |
| C110 | SD-3 | 2012 | 67 | 160 | 144 | 79 | 54.86 | 0 |   |
| C110 | SD-3 | 2014 | 67 | 166 | 147 | 81 | 55.1 | 0 |   |
| C110 | SD-3 | 2016 | 67 | 171 | 156 | 72 | 46.15 | 0 |   |

… (1,201 more rows in the original file)

## shared\_library.bib

[Open the file](inputs/shared_library.bib) · BIB file, 6 KB

```
% SLEQ revision - shared library export, 9 Oct 2026 (VL)
@book{angrist2009, author={Angrist, Joshua D. and Pischke, J{\"o}rn-Steffen}, title={Mostly Harmless Econometrics: An Empiricist's Companion}, publisher={Princeton University Press}, address={Princeton, NJ}, year={2009}}
@article{baker2022, author={Baker, Andrew C. and Larcker, David F. and Wang, Charles C. Y.}, title={How Much Should We Trust Staggered Difference-in-Differences Estimates?}, journal={Journal of Financial Economics}, volume={144}, number={2}, pages={370--395}, year={2022}}
@article{berinsky2005, author={Berinsky, Adam J.}, title={The Perverse Consequences of Electoral Reform in the United States}, journal={American Politics Research}, volume={33}, number={4}, pages={471--491}, year={2005}}
@article{bertrand2004, author={Bertrand, Marianne and Duflo, Esther and Mullainathan, Sendhil}, title={How Much Should We Trust Differences-in-Differences Estimates?}, journal={Quarterly Journal of Economics}, volume={119}, number={1}, pages={249--275}, year={2004}}
@article{brady2011, author={Brady, Henry E. and McNulty, John E.}, title={Turning Out to Vote: The Costs of Finding and Getting to the Polling Place}, journal={American Political Science Review}, volume={105}, number={1}, pages={115--134}, year={2011}}
@article{burden2014, author={Burden, Barry C. and Canon, David T. and Mayer, Kenneth R. and Moynihan, Donald P.}, title={Election Laws, Mobilization, and Turnout: The Unanticipated Consequences of Election Reform}, journal={American Journal of Political Science}, volume={58}, number={1}, pages={95--109}, year={2014}}
@article{callaway2021, author={Callaway, Brantly and Sant'Anna, Pedro H. C.}, title={Difference-in-Differences with Multiple Time Periods}, journal={Journal of Econometrics}, volume={225}, number={2}, pages={200--230}, year={2021}}
@article{cantoni2020, author={Cantoni, Enrico}, title={A Precinct Too Far: Turnout and Voting Costs}, journal={American Economic Journal: Applied Economics}, volume={12}, number={1}, pages={61--85}, year={2020}}
@article{dechaisemartin2020, author={de Chaisemartin, Cl{\'e}ment and D'Haultf{\oe}uille, Xavier}, title={Two-Way Fixed Effects Estimators with Heterogeneous Treatment Effects}, journal={American Economic Review}, volume={110}, number={9}, pages={2964--2996}, year={2020}}
@article{gerber2008, author={Gerber, Alan S. and Green, Donald P. and Larimer, Christopher W.}, title={Social Pressure and Voter Turnout: Evidence from a Large-Scale Field Experiment}, journal={American Political Science Review}, volume={102}, number={1}, pages={33--48}, year={2008}}
@article{gerber2013, author={Gerber, Alan S. and Huber, Gregory A. and Hill, Seth J.}, title={Identifying the Effect of All-Mail Elections on Turnout: Staggered Reform in the Evergreen State}, journal={Political Science Research and Methods}, volume={1}, number={1}, pages={91--116}, year={2013}}
@article{goodmanbacon2021, author={Goodman-Bacon, Andrew}, title={Difference-in-Differences with Variation in Treatment Timing}, journal={Journal of Econometrics}, volume={225}, number={2}, pages={254--277}, year={2021}}
@article{gronke2008, author={Gronke, Paul and Galanes-Rosenbaum, Eva and Miller, Peter A. and Toffey, Daniel}, title={Convenience Voting}, journal={Annual Review of Political Science}, volume={11}, pages={437--455}, year={2008}}
@article{highton2004, author={Highton, Benjamin}, title={Voter Registration and Turnout in the United States}, journal={Perspectives on Politics}, volume={2}, number={3}, pages={507--515}, year={2004}}
@article{kaplan2020, author={Kaplan, Ethan and Yuan, Haishan}, title={Early Voting Laws, Voter Turnout, and Partisan Vote Composition: Evidence from Ohio}, journal={American Economic Journal: Applied Economics}, volume={12}, number={1}, pages={32--60}, year={2020}}
@article{kousser2007, author={Kousser, Thad and Mullin, Megan}, title={Does Voting by Mail Increase Participation? Using Matching to Analyze a Natural Experiment}, journal={Political Analysis}, volume={15}, number={4}, pages={428--445}, year={2007}}
@book{mccool2007, author={McCool, Daniel and Olson, Susan M. and Robinson, Jennifer L.}, title={Native Vote: American Indians, the Voting Rights Act, and the Right to Vote}, publisher={Cambridge University Press}, address={New York}, year={2007}}
@article{mcdonald2001, author={McDonald, Michael P. and Popkin, Samuel L.}, title={The Myth of the Vanishing Voter}, journal={American Political Science Review}, volume={95}, number={4}, pages={963--974}, year={2001}}
@article{riker1968, author={Riker, William H. and Ordeshook, Peter C.}, title={A Theory of the Calculus of Voting}, journal={American Political Science Review}, volume={62}, number={1}, pages={25--42}, year={1968}}
@book{rosenstone1993, author={Rosenstone, Steven J. and Hansen, John Mark}, title={Mobilization, Participation, and Democracy in America}, publisher={Macmillan}, address={New York}, year={1993}}
@article{roth2022, author={Roth, Jonathan}, title={Pretest with Caution: Event-Study Estimates after Testing for Parallel Trends}, journal={American Economic Review: Insights}, volume={4}, number={3}, pages={305--322}, year={2022}}
@article{schroedel2015, author={Schroedel, Jean and Hart, Ryan}, title={Vote Dilution and Suppression in Indian Country}, journal={Studies in American Political Development}, volume={29}, number={1}, pages={40--67}, year={2015}}
@article{stein1998, author={Stein, Robert M.}, title={Introduction: Early Voting}, journal={Public Opinion Quarterly}, volume={62}, number={1}, pages={57--69}, year={1998}}
@article{sunabraham2021, author={Sun, Liyang and Abraham, Sarah}, title={Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects}, journal={Journal of Econometrics}, volume={225}, number={2}, pages={175--199}, year={2021}}
@article{thompson2020, author={Thompson, Daniel M. and Wu, Jennifer A. and Yoder, Jesse and Hall, Andrew B.}, title={Universal Vote-by-Mail Has No Impact on Partisan Turnout or Vote Share}, journal={Proceedings of the National Academy of Sciences}, volume={117}, number={25}, pages={14052--14056}, year={2020}}
@book{wolfinger1980, author={Wolfinger, Raymond E. and Rosenstone, Steven J.}, title={Who Votes?}, publisher={Yale University Press}, address={New Haven, CT}, year={1980}}
```

## site\_roster\_2015-2022.xlsx

[Open the file](inputs/site_roster_2015-2022.xlsx) · Excel workbook, 10 KB

**Sheet: Offers**

| round | rank | community\_id | last\_general | turnout\_last\_general | mean\_prior\_three | change\_pts | status | opened | first\_general\_served | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 1 | C253 | 2014 | 42 | 59.8 | -17.8 | Did not open |   |   | Phone line not installed in time |
| 2015 | 2 | C168 | 2014 | 32.8 | 49.3 | -16.4 | Did not open |   |   | City office and school both declined to host |
| 2015 | 3 | C220 | 2014 | 34.8 | 50.2 | -15.5 | Opened | 2016-10-06 | 2016 | School library |
| 2015 | 4 | C150 | 2014 | 36.4 | 51 | -14.6 | Opened | 2016-10-10 | 2016 | Official also the bilingual poll worker |
| 2015 | 5 | C169 | 2014 | 46.2 | 60.4 | -14.2 | Opened | 2016-10-12 | 2016 | Official also the bilingual poll worker |
| 2015 | 6 | C137 | 2014 | 36.4 | 49 | -12.6 | Did not open |   |   | Trainer could not fly in (weather), window missed |
| 2015 | 7 | C250 | 2014 | 37.4 | 49.8 | -12.5 | Did not open |   |   | No applicant for site official |
| 2015 | 8 | C242 | 2014 | 43.9 | 56.1 | -12.2 | Opened | 2016-10-12 | 2016 | City office |
| 2015 | 9 | C266 | 2014 | 47.2 | 58.6 | -11.4 | Opened | 2016-10-10 | 2016 |   |
| 2015 | 10 | C141 | 2014 | 45.5 | 56.6 | -11.1 | Did not open |   |   | No applicant for site official |
| 2015 | 11 | C254 | 2014 | 41.2 | 52.3 | -11.1 | Opened | 2016-10-17 | 2016 |   |
| 2015 | 12 | C244 | 2014 | 49.5 | 60 | -10.5 | Opened | 2016-08-29 | 2016 | School library |
| 2015 | 13 | C261 | 2014 | 56.2 | 66.5 | -10.3 | Opened | 2016-09-19 | 2016 |   |
| 2015 | 14 | C151 | 2014 | 46.9 | 57.1 | -10.1 | Did not open |   |   | Council asked to wait a year; funds lapsed |
| 2015 | 15 | C119 | 2014 | 62 | 72 | -10.1 | Did not open |   |   | Trainer could not fly in (weather), window missed |
| 2015 | 16 | C216 | 2014 | 41.1 | 51.1 | -10 | Did not open |   |   | No applicant for site official |
| 2015 | 17 | C156 | 2014 | 50.7 | 60.7 | -10 | Opened | 2016-09-26 | 2016 |   |
| 2015 | 18 | C235 | 2014 | 53.4 | 63.2 | -9.8 | Opened | 2016-08-22 | 2016 | Official also the bilingual poll worker |
| 2015 | 19 | C243 | 2014 | 50.4 | 59.9 | -9.5 | Did not open |   |   | Official did not complete training |
| 2015 | 20 | C167 | 2014 | 56.6 | 66 | -9.3 | Did not open |   |   | Council asked to wait a year; funds lapsed |
| 2015 | 21 | C142 | 2014 | 34.3 | 43.6 | -9.3 | Did not open |   |   | City office and school both declined to host |
| 2015 | 22 | C225 | 2014 | 41.1 | 50.2 | -9.1 | Opened | 2016-08-31 | 2016 | Tribal council office |
| 2015 | 23 | C114 | 2014 | 45 | 53.8 | -8.8 | Opened | 2016-08-30 | 2016 |   |
| 2015 | 24 | C123 | 2014 | 58.1 | 66.8 | -8.7 | Opened | 2016-08-29 | 2016 | Washeteria annex |
| 2015 | 25 | C118 | 2014 | 49.7 | 58.3 | -8.6 | Opened | 2016-09-28 | 2016 | City office |
| 2015 | 26 | C192 | 2014 | 55.7 | 64.2 | -8.5 | Did not open |   |   | Official selected, left village before training |
| 2015 | 27 | C229 | 2014 | 55.3 | 63.8 | -8.5 | Opened | 2016-08-29 | 2016 |   |
| 2015 | 28 | C186 | 2014 | 45.2 | 53.5 | -8.4 | Did not open |   |   | No applicant for site official |
| 2015 | 29 | C232 | 2014 | 41.9 | 50.2 | -8.2 | Opened | 2016-09-02 | 2016 |   |
| 2015 | 30 | C152 | 2014 | 48.5 | 56.8 | -8.2 | Opened | 2016-08-30 | 2016 |   |
| 2015 | 31 | C122 | 2014 | 28.2 | 35.8 | -7.6 | Opened | 2016-09-07 | 2016 | School library |
| 2015 | 32 | C112 | 2014 | 60 | 67.5 | -7.5 | Did not open |   |   | Official did not complete training |
| 2015 | 33 | C199 | 2014 | 55.5 | 63 | -7.5 | Opened | 2016-09-23 | 2016 | Two officials, sisters |
| 2015 | 34 | C256 | 2014 | 37.9 | 45.3 | -7.4 | Opened | 2016-09-29 | 2016 |   |
| 2015 | 35 | C197 | 2014 | 46.5 | 53.9 | -7.4 | Did not open |   |   | Official selected, left village before training |
| 2015 | 36 | C258 | 2014 | 35.1 | 42.3 | -7.3 | Did not open |   |   | Official did not complete training |
| 2015 | 37 | C202 | 2014 | 58.2 | 65.4 | -7.2 | Did not open |   |   | Council asked to wait a year; funds lapsed |
| 2015 | 38 | C121 | 2014 | 39.2 | 46.2 | -7 | Did not open |   |   | City office and school both declined to host |
| 2015 | 39 | C161 | 2014 | 56.4 | 63.3 | -6.9 | Opened | 2016-08-22 | 2016 | School library |
| 2015 | 40 | C259 | 2014 | 65.1 | 71.8 | -6.7 | Opened | 2016-09-15 | 2016 |   |
| 2017 | 1 | C217 | 2016 | 49.4 | 62.8 | -13.4 | Did not open |   |   | Official selected, left village before training |
| 2017 | 2 | C166 | 2016 | 53.8 | 65.2 | -11.4 | Opened | 2018-09-05 | 2018 |   |
| 2017 | 3 | C140 | 2016 | 46.8 | 57.5 | -10.8 | Opened | 2018-09-10 | 2018 |   |
| 2017 | 4 | C236 | 2016 | 40 | 50.1 | -10.1 | Opened | 2018-10-11 | 2018 | Washeteria annex |
| 2017 | 5 | C173 | 2016 | 53.3 | 62.8 | -9.5 | Did not open |   |   | Phone line not installed in time |
| 2017 | 6 | C179 | 2016 | 62.1 | 71.3 | -9.2 | Opened | 2018-08-20 | 2018 | Washeteria annex |
| 2017 | 7 | C219 | 2016 | 46.5 | 53.9 | -7.4 | Opened | 2018-10-02 | 2018 | Official also the bilingual poll worker |
| 2017 | 8 | C144 | 2016 | 49.7 | 57 | -7.3 | Did not open |   |   | Building lost heat, no alternative space |
| 2017 | 9 | C251 | 2016 | 45.9 | 51.4 | -5.6 | Opened | 2018-08-24 | 2018 |   |
| 2017 | 10 | C212 | 2016 | 53.3 | 58.7 | -5.5 | Did not open |   |   | Building lost heat, no alternative space |
| 2017 | 11 | C134 | 2016 | 37.6 | 42.9 | -5.3 | Opened | 2018-10-11 | 2018 |   |
| 2017 | 12 | C153 | 2016 | 41.3 | 45.2 | -3.9 | Did not open |   |   | Official resigned in September |
| 2017 | 13 | C157 | 2016 | 54.9 | 58.7 | -3.8 | Opened | 2018-10-03 | 2018 | School library |
| 2017 | 14 | C196 | 2016 | 52.3 | 56.1 | -3.8 | Opened | 2018-08-31 | 2018 | City office |
| 2017 | 15 | C257 | 2016 | 61 | 64.6 | -3.6 | Opened | 2018-09-19 | 2018 | Official also the bilingual poll worker |
| 2017 | 16 | C139 | 2016 | 49 | 52.4 | -3.4 | Did not open |   |   | Official selected, left village before training |
| 2017 | 17 | C240 | 2016 | 53.4 | 56.6 | -3.2 | Did not open |   |   | No applicant for site official |
| 2017 | 18 | C109 | 2016 | 48.5 | 51.3 | -2.9 | Opened | 2018-09-05 | 2018 |   |
| 2017 | 19 | C248 | 2016 | 41.9 | 44.6 | -2.7 | Did not open |   |   | Building lost heat, no alternative space |

… (12 more rows in the original file)

**Sheet: About this list**

- Village early-voting sites: offers and openings, 2015-2022
- Kept by the Bering Rim Tribal Data Consortium for the Village Voting Access Partnership. Contact: Elijah Myers.
- The Partnership ran three rounds (2015, 2017, 2021). In each, communities were ranked on turnout in the most recent general election minus their own average over the three general elections before it, and offers went down the list from the largest drop until that round's money was committed: 40 offers, then 24, then 7.
- Turnout here is all voters credited with voting, any method, over estimated voting-age population.
- A community that had already been offered a site was not ranked again. Permanent by-mail precincts were not ranked.
- An offer turned into a site only if a local official was recruited, trained and had somewhere to sit before the next general election. Offers that fell through were not carried over.
- Every site that opened has been open in each general election since.
- Last updated 11 March 2026 (EM).

## sovc\_district\_summary.xlsx

[Open the file](inputs/sovc_district_summary.xlsx) · Excel workbook, 9 KB

**Sheet: District summary**

| Statement of Votes Cast: district summary lines, general elections 2008-2024 |   |   |   |   |
|---|---|---|---|---|
| Transcribed from the Division of Elections certified PDFs, A. Gardner, Feb 2026. Four study districts only, masked as in the panel, on 2024 boundaries throughout. |   |   |   |   |
| Election | District | Line | Precincts reporting | Ballots counted |
| 2008-11-04 | SD-1 | District 1 - Precinct rows, subtotal | 42 | 5652 |
| 2008-11-04 | SD-1 | District 1 - Absentee |   | 597 |
| 2008-11-04 | SD-1 | District 1 - Early voting |   | 141 |
| 2008-11-04 | SD-1 | District 1 - Question |   | 62 |
| 2008-11-04 | SD-1 | District 1 - District total |   | 6452 |
| 2008-11-04 | SD-2 | District 2 - Precinct rows, subtotal | 36 | 4417 |
| 2008-11-04 | SD-2 | District 2 - Absentee |   | 434 |
| 2008-11-04 | SD-2 | District 2 - Early voting |   | 117 |
| 2008-11-04 | SD-2 | District 2 - Question |   | 49 |
| 2008-11-04 | SD-2 | District 2 - District total |   | 5017 |
| 2008-11-04 | SD-3 | District 3 - Precinct rows, subtotal | 47 | 5505 |
| 2008-11-04 | SD-3 | District 3 - Absentee |   | 619 |
| 2008-11-04 | SD-3 | District 3 - Early voting |   | 133 |
| 2008-11-04 | SD-3 | District 3 - Question |   | 56 |
| 2008-11-04 | SD-3 | District 3 - District total |   | 6313 |
| 2008-11-04 | SD-4 | District 4 - Precinct rows, subtotal | 21 | 3078 |
| 2008-11-04 | SD-4 | District 4 - Absentee |   | 269 |
| 2008-11-04 | SD-4 | District 4 - Early voting |   | 93 |
| 2008-11-04 | SD-4 | District 4 - Question |   | 22 |
| 2008-11-04 | SD-4 | District 4 - District total |   | 3462 |
| 2010-11-02 | SD-1 | District 1 - Precinct rows, subtotal | 42 | 5311 |
| 2010-11-02 | SD-1 | District 1 - Absentee |   | 523 |
| 2010-11-02 | SD-1 | District 1 - Early voting |   | 134 |
| 2010-11-02 | SD-1 | District 1 - Question |   | 39 |
| 2010-11-02 | SD-1 | District 1 - District total |   | 6007 |
| 2010-11-02 | SD-2 | District 2 - Precinct rows, subtotal | 36 | 4279 |
| 2010-11-02 | SD-2 | District 2 - Absentee |   | 372 |
| 2010-11-02 | SD-2 | District 2 - Early voting |   | 107 |
| 2010-11-02 | SD-2 | District 2 - Question |   | 33 |
| 2010-11-02 | SD-2 | District 2 - District total |   | 4791 |
| 2010-11-02 | SD-3 | District 3 - Precinct rows, subtotal | 47 | 5130 |
| 2010-11-02 | SD-3 | District 3 - Absentee |   | 574 |
| 2010-11-02 | SD-3 | District 3 - Early voting |   | 129 |
| 2010-11-02 | SD-3 | District 3 - Question |   | 41 |
| 2010-11-02 | SD-3 | District 3 - District total |   | 5874 |
| 2010-11-02 | SD-4 | District 4 - Precinct rows, subtotal | 21 | 3056 |
| 2010-11-02 | SD-4 | District 4 - Absentee |   | 242 |
| 2010-11-02 | SD-4 | District 4 - Early voting |   | 68 |
| 2010-11-02 | SD-4 | District 4 - Question |   | 19 |
| 2010-11-02 | SD-4 | District 4 - District total |   | 3385 |
| 2012-11-06 | SD-1 | District 1 - Precinct rows, subtotal | 42 | 5752 |
| 2012-11-06 | SD-1 | District 1 - Absentee |   | 599 |
| 2012-11-06 | SD-1 | District 1 - Early voting |   | 151 |
| 2012-11-06 | SD-1 | District 1 - Question |   | 54 |
| 2012-11-06 | SD-1 | District 1 - District total |   | 6556 |
| 2012-11-06 | SD-2 | District 2 - Precinct rows, subtotal | 36 | 4306 |
| 2012-11-06 | SD-2 | District 2 - Absentee |   | 452 |
| 2012-11-06 | SD-2 | District 2 - Early voting |   | 116 |
| 2012-11-06 | SD-2 | District 2 - Question |   | 38 |
| 2012-11-06 | SD-2 | District 2 - District total |   | 4912 |
| 2012-11-06 | SD-3 | District 3 - Precinct rows, subtotal | 47 | 5353 |
| 2012-11-06 | SD-3 | District 3 - Absentee |   | 676 |
| 2012-11-06 | SD-3 | District 3 - Early voting |   | 152 |
| 2012-11-06 | SD-3 | District 3 - Question |   | 52 |
| 2012-11-06 | SD-3 | District 3 - District total |   | 6233 |
| 2012-11-06 | SD-4 | District 4 - Precinct rows, subtotal | 21 | 2987 |
| 2012-11-06 | SD-4 | District 4 - Absentee |   | 298 |

… (123 more rows in the original file)

## voter\_history\_by\_community.csv

[Open the file](inputs/voter_history_by_community.csv) · CSV table, 33 KB

| community\_id | district | election\_year | voted\_election\_day | voted\_early\_in\_person | voted\_absentee\_mail | voted\_question |
|---|---|---|---|---|---|---|
| C101 | SD-1 | 2008 | 173 | 5 | 13 | 0 |
| C102 | SD-4 | 2008 | 56 | 1 | 4 | 0 |
| C104 | SD-2 | 2008 | 100 | 5 | 13 | 4 |
| C107 | SD-1 | 2008 | 176 | 6 | 10 | 2 |
| C108 | SD-3 | 2008 | 103 | 5 | 8 | 0 |
| C109 | SD-4 | 2008 | 73 | 2 | 3 | 1 |
| C110 | SD-3 | 2008 | 89 | 3 | 11 | 1 |
| C111 | SD-3 | 2008 | 79 | 3 | 2 | 1 |
| C112 | SD-4 | 2008 | 406 | 11 | 22 | 2 |
| C114 | SD-2 | 2008 | 379 | 4 | 19 | 2 |
| C115 | SD-3 | 2008 | 124 | 1 | 6 | 0 |
| C116 | SD-1 | 2008 | 83 | 2 | 3 | 1 |
| C117 | SD-4 | 2008 | 123 | 10 | 21 | 0 |
| C118 | SD-2 | 2008 | 174 | 6 | 24 | 2 |
| C119 | SD-3 | 2008 | 144 | 2 | 16 | 1 |
| C121 | SD-2 | 2008 | 95 | 4 | 14 | 1 |
| C122 | SD-2 | 2008 | 75 | 3 | 6 | 0 |
| C123 | SD-3 | 2008 | 146 | 1 | 11 | 1 |
| C124 | SD-1 | 2008 | 23 | 3 | 6 | 0 |
| C125 | SD-1 | 2008 | 151 | 1 | 3 | 0 |
| C126 | SD-2 | 2008 | 80 | 1 | 12 | 0 |
| C128 | SD-3 | 2008 | 66 | 2 | 5 | 0 |
| C129 | SD-2 | 2008 | 22 | 1 | 5 | 0 |
| C130 | SD-2 | 2008 | 101 | 4 | 6 | 0 |
| C131 | SD-3 | 2008 | 192 | 3 | 20 | 2 |
| C132 | SD-4 | 2008 | 158 | 4 | 19 | 4 |
| C133 | SD-3 | 2008 | 197 | 7 | 22 | 0 |
| C134 | SD-2 | 2008 | 184 | 3 | 21 | 1 |
| C135 | SD-4 | 2008 | 127 | 1 | 7 | 1 |
| C136 | SD-4 | 2008 | 90 | 1 | 9 | 1 |
| C137 | SD-3 | 2008 | 103 | 6 | 5 | 0 |
| C138 | SD-4 | 2008 | 125 | 2 | 4 | 1 |
| C139 | SD-3 | 2008 | 87 | 4 | 8 | 1 |
| C140 | SD-3 | 2008 | 80 | 3 | 6 | 1 |
| C141 | SD-3 | 2008 | 109 | 4 | 10 | 3 |
| C142 | SD-1 | 2008 | 168 | 9 | 18 | 3 |
| C144 | SD-1 | 2008 | 65 | 1 | 12 | 1 |
| C145 | SD-4 | 2008 | 106 | 4 | 12 | 0 |
| C146 | SD-3 | 2008 | 87 | 4 | 12 | 0 |
| C147 | SD-2 | 2008 | 94 | 3 | 7 | 5 |
| C149 | SD-3 | 2008 | 259 | 5 | 26 | 1 |
| C150 | SD-2 | 2008 | 57 | 0 | 1 | 1 |
| C151 | SD-3 | 2008 | 302 | 2 | 18 | 1 |
| C152 | SD-3 | 2008 | 93 | 2 | 11 | 1 |
| C153 | SD-3 | 2008 | 56 | 2 | 3 | 0 |
| C154 | SD-2 | 2008 | 106 | 3 | 7 | 0 |
| C155 | SD-3 | 2008 | 129 | 1 | 20 | 4 |
| C156 | SD-3 | 2008 | 83 | 1 | 9 | 1 |
| C157 | SD-4 | 2008 | 142 | 4 | 16 | 3 |
| C158 | SD-4 | 2008 | 59 | 5 | 5 | 0 |
| C159 | SD-2 | 2008 | 115 | 1 | 15 | 0 |
| C161 | SD-2 | 2008 | 126 | 5 | 13 | 0 |
| C162 | SD-1 | 2008 | 324 | 14 | 66 | 9 |
| C163 | SD-1 | 2008 | 391 | 10 | 26 | 1 |
| C164 | SD-1 | 2008 | 69 | 4 | 6 | 3 |
| C165 | SD-2 | 2008 | 179 | 7 | 19 | 3 |
| C166 | SD-4 | 2008 | 175 | 0 | 4 | 0 |
| C167 | SD-3 | 2008 | 158 | 3 | 17 | 1 |
| C168 | SD-1 | 2008 | 51 | 1 | 3 | 1 |

… (1,255 more rows in the original file)
