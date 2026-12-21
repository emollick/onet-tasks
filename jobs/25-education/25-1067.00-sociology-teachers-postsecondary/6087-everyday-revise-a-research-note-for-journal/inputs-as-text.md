# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NYCBS2024\_codebook.pdf

[Open the file](inputs/NYCBS2024_codebook.pdf) · PDF, 47 KB

```
--- page 1 of 3 ---
NYCBS 2024 · Codebook v1.2
Page 1
New York City Congregations and Buildings Survey, 2024
Study description and codebook · Center for Urban Congregations, Stuyvesant Park Theological Seminary
Prepared by Andrew Snyder, survey manager · Version 1.2, March 14, 2025 · Data file:
nycbs2024_congregations.csv
1. Study design
Population. Congregations of any religious tradition meeting for worship at least monthly at a fixed location in the
five boroughs.
Frame and sample. The frame is a list of 5,738 congregations built from denominational directories, city property
records, and street canvassing in 2023. It was sorted by borough and ZIP code, and a systematic sample of 700
was drawn with a random start. Every congregation had the same chance of selection. No weights are needed or
supplied.
Field period. February 12 to November 7, 2024. One key informant per congregation. Telephone first, then a web
link, then a visit. Interviews in English, Spanish, Haitian Creole, Korean, and Mandarin. Median length 34 minutes.
Outcome of the sample.
Final disposition
Cases
Complete interview (I)
334
Partial interview, broken off before section D, not in file (P)
11
Refusal and break-off (R)
96
Non-contact (NC)
142
Other eligible non-interview: language, illness, informant never available (O)
29
Unknown eligibility: could not establish whether congregation was still active (UH/UO)
38
Not eligible: closed, merged, duplicate listing, or not a congregation
50
Total sample
700
2. Variables in the file
One row per completed interview, 334 rows. Negative values are missing-data codes: −1 inapplicable, −8 don’t
know, −9 refused. Variables with no negative code listed are complete.
Variable
Item
Question or source
Values (number of cases)
caseid
Sample case number. List was in borough and ZIP order,
so numbers run the same way.
1001–1700
intdate
Date interview completed
2024-02-12 to 2024-11-07
mode
Interview mode
1 = telephone (188)
2 = web (110)
3 = in person (36)
informant
A2
Role of informant
1 = senior or only clergy (182)
2 = other clergy (51)
3 = lay leader (60)
4 = administrator or secretary (41)
intlang
Language of interview
1 = English (302)
2 = Spanish (21)
3 = Haitian Creole (2)
4 = Korean or Mandarin (9)
borough
frame
Borough
1 = Manhattan (51)
2 = Bronx (71)
3 = Brooklyn (124)
4 = Queens (68)
5 = Staten Island (20)

--- page 2 of 3 ---
NYCBS 2024 · Codebook v1.2
Page 2
Variable
Item
Question or source
Values (number of cases)
cd
frame
Community district. First digit is borough.
101 to 503 (59 districts)
cd_pov
merged
Percent of district residents below the poverty line. Added
by the Center from public district profiles, rounded.
7 to 39
trad
A5–A7
Religious tradition, coded by the Center from
denomination, self-description, and majority race of
attenders
1 = Roman Catholic (30)
2 = Mainline Protestant (56)
3 = Black Protestant (80)
4 = Evangelical or Pentecostal (93)
5 = Jewish (41)
6 = Muslim (13)
7 = Other (21)
founded
A9
“In what year was this congregation founded?”
1843 to 2018
−8 = don’t know (6)
attend
B1
“How many people, adults and children, attend worship in
a typical week, counting all services?” Midpoint entered if
a range was given.
12 to 1,850
−8 = don’t know (4)
trend
B2
“Over the past five years, has average attendance
increased, stayed about the same, or decreased?”
1 = increased (50)
2 = about the same (104)
3 = decreased (172)
−8 = don’t know (8)
pct_fb
B4
“About what percentage of your regular adult attenders
were born outside the United States?” Rounded to
nearest 5.
0 to 100
−8 = don’t know (9)
tenure
C1
“Does your congregation own the building where it holds
its main worship services, or do you use space that
belongs to someone else?”
1 = owns (224)
2 = leases from a non-religious owner
(49)
3 = rents or uses space in another
congregation’s building (44)
4 = other space (school, community
center, home) (17)
seats
C2
[IF C1 = 1] “How many people can be seated in the
largest worship space in the building?” Rounded to
nearest 10.
50 to 1,330
−1 = inapplicable (110)
−8 = don’t know (8)
host
C4
[IF C1 = 1] “Not counting your own congregation, does
any other congregation regularly hold worship services in
your building? By regularly I mean at least once a month.”
1 = yes (102)
0 = no (122)
−1 = inapplicable, does not own (110)
n_hosted
C5
[IF C4 = 1] “How many other congregations?” Set to 0 if
C4 = 0.
0 = none (122)
1 = one (66)
2 = two (24)
3 = three (9)
4 = four (3)
−1 = inapplicable, does not own (110)
income
E2
“What was the congregation’s total income from all
sources in the last fiscal year?” Includes offerings, dues,
endowment draw, and any rent or fees paid by other
users of the building. Excludes schools with separate
books.
10,000 to $9,000,000
−8 = don’t know (15)
−9 = refused (17)
pr01–pr14
D1
See next table
0 = no, 1 = yes
intnote
Interviewer’s note, as typed. R = respondent; f/u =
follow-up; bldg = building; svcs = services.
text (37 cases)

--- page 3 of 3 ---
NYCBS 2024 · Codebook v1.2
Page 3
3. Social service activities (D1)
Read to informant: “Now I am going to read a list of activities. For each one, please tell me whether your
congregation itself ran it, or formally co-sponsored it, at any time in the past 12 months. Please do not count
activities run by other congregations or groups that use your building, unless your congregation was a formal
co-sponsor.” For pr13 and pr14 the wording was: “In the past 12 months, has your congregation provided meeting
space for …?”
Variable
Activity
Yes
%
pr01
Food pantry or grocery distribution
136
41
pr02
Soup kitchen or other hot meals
101
30
pr03
Clothing or household goods
121
36
pr04
Emergency cash, rent, or utility help
112
34
pr05
English or citizenship classes
81
24
pr06
After-school program or tutoring
76
23
pr07
Day care or preschool
43
13
pr08
Programs for seniors
93
28
pr09
Health screening or clinic
61
18
pr10
Job readiness or job placement
55
16
pr11
Shelter beds or overnight respite
38
11
pr12
Legal or immigration help
47
14
pr13
Meeting space for self-help or 12-step groups
90
27
pr14
Meeting space for tenant or community associations
74
22
```

## RUS-26-041\_decision\_and\_reviews.pdf

[Open the file](inputs/RUS-26-041_decision_and_reviews.pdf) · PDF, 70 KB

```
--- page 1 of 3 ---
Religion and Urban Society · RUS-26-041
Page 1
Religion and Urban Society
A quarterly journal of research on religion in city life · Editorial Office
June 8, 2026
Dr. Brenda Reed
Center for Urban Congregations
Stuyvesant Park Theological Seminary
New York, NY
RE: RUS-26-041, “Under One Roof: Building Sharing and Social Service Provision among New York
City Congregations” (Research Note)
Decision: Revise and resubmit. Revision due June 29, 2026
Dear Dr. Reed,
Two reviewers have now read your research note. Both like the question and the data, and so do I. Nobody
has looked at the host side of building sharing with a survey of this kind. Both also have doubts about
whether the analysis supports what the note says, and I share them. I invite you to revise.
The reviews are below. So that you are not guessing at which advice to take, this is what I need to see:
1.  The main model. Follow Reviewer 1. Limit the analysis to congregations that own their building.
Estimate a negative binomial model of the 14-item count, with hosting, logged attendance, logged
annual income, a logged measure of building size if you collected one, and the tradition, nativity,
poverty, and borough controls you already have. Cluster the standard errors on community district. Give
incidence rate ratios, and give the average marginal effect of hosting in programs so that readers can
judge its size. This replaces the OLS model.
2.  The small-congregation claim. Test it as Reviewer 2 asks. If the test does not support it, it goes, from
the abstract onward.
3.  Sensitivity. One compact table will do. I want to see the hosting estimate without income, on the larger
sample that allows; with the two space-lending items taken out of the count; and with attendance trend
added, if you have it.
4.  Claims. One cross-section cannot tell us that hosting raises service provision. The language and the
policy advice should match the design.
5.  Framing. Reviewer 2’s fourth point is the one most likely to make this note worth citing. Please take it
seriously, and keep it short.
The research note limits still apply (see the author guidelines). Please send the revised manuscript and a
point-by-point response to both reviewers. I expect to decide on the revision myself, though I may show
your response to Reviewer 1.
Sincerely,
Donald Kealoha
Editor, Religion and Urban Society

--- page 2 of 3 ---
Religion and Urban Society · RUS-26-041
Page 2
Reviewer 1
This note asks whether congregations that host other congregations in their buildings run more social service
programs. It is a good question and the survey looks like a real asset. My concerns are with the analysis. I
think all of them can be dealt with using the data the authors have.
1. Who is being compared with whom. Congregations that do not own a building cannot host, and the
authors code them as zero. The reference group therefore mixes owners who choose not to host with
renters and storefronts who never had the choice. Part of the “hosting effect” may be an owning effect.
The comparison the authors want is among owners, and the sample should be limited to them.
2. The outcome is a count. It runs from 0 to 14, is bunched at the low end, and is almost certainly
overdispersed. OLS is the wrong tool. Please use a negative binomial model, show evidence on
overdispersion relative to Poisson, and present results in a form readers can interpret.
3. Money and building size. The authors collected income and then set it aside because some values were
missing. Income is an obvious confounder. So is the size of the building: a church with 800 seats is
more likely to attract tenants and also has more room for a pantry. If the survey has any measure of
building size, it belongs in the model. Attendance and income are both badly skewed and should be
logged.
4. Clustering. Congregations in the same community district share a poverty rate and much else. The
standard errors should reflect this.
5. Missing data. The note says only “after listwise deletion.” How many cases are lost, and on which
variables? Are the cases lost to missing income different from the rest? A model without income on the
larger sample would help here.
Smaller points. (a) Table 1 should show hosts and non-hosts side by side. For skewed variables give
medians as well as means. (b) How was the response rate calculated? 334 of 700 is completes over
everything sampled, which is not a standard rate. Please report AAPOR Response Rate 1. (c) It is not
stated how often another congregation must worship in the building to count as “regularly.”
Reviewer 2
I enjoyed this note and learned from it. The neglect of hosts in the literature on immigrant congregations is
real. My comments are partly about evidence and partly about what the authors think is going on.
1. Small congregations. The paper’s most striking claim is that hosting matters most for small
congregations. The evidence is that the coefficient is significant in one subsample and not in the other.
That is not a test of a difference. Please estimate the interaction of hosting with (logged) attendance in
the full model. Because interactions in count models do not translate directly to the count scale, please
also compare the predicted difference between hosts and non-hosts at two sizes, say 50 and 300
attenders. Mize (2019) is a good guide. If the difference is not there, the claim should come out.
2. What is being counted. Two worries. First, if a host’s tenant runs a pantry in the basement, does the
host’s informant report it? If so the result is close to circular. What exactly were informants told?
Second, I see from the authors’ list of activities, which they kindly supplied through the editor, that two
of the 14 items are lending space: to self-help groups, and to tenant or community associations. A
congregation that lends its space to other congregations will also lend it to others. Does the result hold
with those two items removed?

--- page 3 of 3 ---
Religion and Urban Society · RUS-26-041
Page 3
3. Cause and selection. The note says that hosting “leads” congregations to run more programs, that it
“increases” the number, and that it “allows” small congregations to do more. These are cross-sectional
data. It may be that congregations already busy with service work are more open to hosting. It may also
be that hosting is what declining congregations do to pay the boiler bill, in which case hosts differ from
non-hosts in ways the model does not capture. If the survey asked about growth or decline, please use it.
The advice to denominational officials goes well beyond the evidence.
4. What is the mechanism? The authors offer slack resources and stop there. I can think of a second
account: contact. In Unanticipated Gains, Small (2009) shows how childcare centers connect the people
in them to one another and to outside organizations, often without anyone intending it. A hosted
congregation might likewise bring its host volunteers, knowledge of needs, and links to agencies. On the
other hand, McRoberts (2003), in Streets of Glory, describes a Boston neighborhood dense with
congregations, many of whose members commuted in and had little to do with the residents around
them. Being near one another did not make ties. Two congregations might share a building for years and
share nothing else. The authors should set out both accounts and say plainly what their results can and
cannot tell us about them. Once income and building size are controlled, I would think the simple
version of the slack story has a harder time.
References
McRoberts, Omar M. 2003. Streets of Glory: Church and Community in a Black Urban Neighborhood.
Chicago: University of Chicago Press.
Mize, Trenton D. 2019. “Best Practices for Estimating, Interpreting, and Presenting Nonlinear Interaction
Effects.” Sociological Science 6:81–117.
Small, Mario Luis. 2009. Unanticipated Gains: Origins of Network Inequality in Everyday Life. New York:
Oxford University Press.
```

## RUS-26-041\_manuscript\_v1.docx

[Open the file](inputs/RUS-26-041_manuscript_v1.docx) · Word document, 43 KB

Research Note

Manuscript RUS-26-041 (blinded for review)

#### Abstract

Many urban congregations open their buildings to other congregations, yet research on religious social services has paid little attention to the practice. Using a 2024 survey of 321 New York City congregations, we ask whether hosting another congregation affects the number of social service programs a congregation runs. Hosting congregations operate 1.3 more programs than other congregations, net of attendance, religious tradition, member nativity, neighborhood poverty, and borough. The effect is strongest among small congregations: below 100 attenders, hosting adds 1.5 programs, while among larger congregations it makes no significant difference. Building sharing allows small congregations to do more than their numbers would predict. We conclude that shared space expands the service capacity of urban religion, and that denominations and city agencies seeking to enlarge the faith-based safety net should encourage it.

*Keywords:* congregations, social services, building sharing, religious organizations, New York City

On a Sunday in Brooklyn or the Bronx it is common for one building to hold several congregations. A mainline Protestant church worships at ten; a Pentecostal congregation that began in a member’s living room takes the sanctuary at one; a third group meets in the parish hall on Friday night. Property is expensive in New York, many older congregations own more space than they can fill, and many newer ones own none. The result is a dense set of arrangements in which one congregation acts as host to another.

Scholars of religion have noticed these arrangements, mainly in studies of immigrant religion, where shared buildings appear as a stage in the life of a new congregation (Ebaugh and Chafetz 2000; Warner and Wittner 1998). What hosting means for the congregation that owns the building has received much less attention. This research note takes up one part of that question. We ask whether congregations that host others provide more social services than congregations that do not. Drawing on a 2024 survey of New York City congregations, we show that hosting leads congregations to run substantially more programs, and that small congregations gain the most.

The question matters for two reasons. Congregations are a visible part of the local safety net in New York, and what they can do depends on resources that are unevenly spread among them. Buildings are among the largest of those resources, and they are under pressure. Congregations with aging properties and fewer people in the pews face a choice among selling, closing, and finding other users for their space. If sharing a building also changes what a congregation does for its neighbors, then the decision has consequences beyond the congregation’s own budget.

#### Congregations, Space, and Social Services

A large majority of American congregations take some part in social service work, but for most of them the part is small. National data show that the typical congregation supports a few activities, that these lean toward food, clothing, and other short-term help, and that they depend on small groups of volunteers (Chaves 2004; Chaves and Eagle 2016; Chaves and Tsitsos 2001). Studies of urban congregations paint a fuller picture of local provision (Ammerman 2005; Cnaan et al. 2002), and longitudinal work suggests that involvement has changed over time (Fulton 2016). Across this literature the most consistent predictor of service activity is size. Larger congregations have more people to volunteer and more money to spend. Religious tradition and racial composition also matter (Tsitsos 2003).

Buildings have figured in this work mostly as background. Yet space is one of the main things a congregation has to offer. A fellowship hall, a commercial kitchen, and a set of classrooms are idle for much of the week, and a food pantry or an after-school program requires exactly these. Organizational theory has long held that slack, meaning resources beyond what current operations require, allows organizations to take on new activity (Cyert and March 1963). A congregation that hosts another has already turned slack space to use. It has worked out keys, insurance, cleaning, and schedules, and it has accepted the idea that the building serves people other than its own members. We expect that these capacities carry over into service provision.

The immigrant religion literature gives some reason to think so. Case studies of new congregations describe hosts who lend more than a room: they share office equipment, introduce newcomers to local officials, and now and then join in a holiday meal or a clothing drive (Ebaugh and Chafetz 2000). These accounts also describe friction over noise, kitchens, parking, and rent. They are written for the most part from the standpoint of the guest. To our knowledge no study has used survey data to compare congregations that host with those that do not.

*Hypothesis 1:* Congregations that host another congregation provide more social service programs than congregations that do not.

We further expect the effect of hosting to depend on size. Large congregations have the staff and volunteers to run programs whether or not they share their buildings. For small congregations, hosting may make the difference.

*Hypothesis 2:* The effect of hosting on service provision is greater for small congregations than for large ones.

#### Data and Methods

Data come from a survey of congregations in the five boroughs of New York City carried out by \[name of center withheld\] between February and November 2024. A systematic sample of 700 was drawn from a list of congregations compiled from denominational directories, property records, and field canvassing. One informant in each congregation, usually the senior clergyperson, was interviewed by telephone, on the web, or in person. We completed 334 interviews, a response rate of 48 percent. After listwise deletion the analytic sample is 321 congregations.

The dependent variable is a count of 14 social service activities that the congregation ran in the past 12 months, among them food pantries, hot meals, emergency cash help, English or citizenship classes, after-school programs, health screening, and immigration assistance. The count ranges from 0 to 14 with a mean of 3.3.

A count of activities is a measure of breadth. It does not tell us how many people a program serves, how often it meets, or how much the congregation spends on it. A pantry open one morning a month and a pantry open five days a week each count once. Breadth is nonetheless the measure most often used in congregational surveys, and it captures what concerns us here, which is the range of activity a congregation is able to take on.

The independent variable is whether another congregation regularly holds worship services in the respondent’s building. Of the 224 congregations that own their building, 102 (46 percent) host at least one other congregation, and 36 of these host more than one. Congregations that do not own a building were not asked the question and are coded 0.

Hosting in our data covers a wide range of arrangements. Some hosts rent the sanctuary to a single congregation under a written agreement. Others have three or four groups in the building on a weekend, with terms that were settled years ago and have not been revisited. We do not distinguish among these arrangements in the analysis and treat hosting as a yes-or-no condition.

We control for average weekly attendance (in hundreds), religious tradition (mainline Protestant is the reference category), the percentage of regular adult attenders born outside the United States, the poverty rate of the community district in which the congregation is located, and borough. The survey also asked for annual income, but a number of informants could not or would not report it, and we do not use it here. We estimate the models by ordinary least squares regression. To examine Hypothesis 2 we estimate the model separately for congregations with fewer than 100 weekly attenders and those with 100 or more.

#### Results

Table 1 describes the sample. The average congregation draws 148 people a week, though the median is 85. About two-thirds (67 percent) own their buildings, and just under a third (31 percent) host another congregation. The most common activities are food pantries (41 percent of all congregations surveyed), distribution of clothing or household goods (36 percent), and emergency cash or rent assistance (34 percent).

Table 2 presents the regression results. Hosting has a strong positive effect on service provision. Net of the controls, a congregation that hosts another runs 1.29 more programs than one that does not (p \< .001), which is more than a third of the sample mean. Attendance also matters, with each additional 100 attenders associated with 0.49 more programs. To match the effect of hosting, a congregation would need to grow by about 262 attenders. Differences among religious traditions are not significant once the other variables are held constant, and neither member nativity nor neighborhood poverty is significant. Hypothesis 1 is supported.

Separate models by size support Hypothesis 2. Among the 185 congregations with fewer than 100 attenders, hosting increases the number of programs by 1.54 (SE = 0.35, p \< .001). Among the 136 larger congregations the coefficient is 0.86 (SE = 0.49) and is not statistically significant. The benefits of hosting are thus concentrated in small congregations.

#### Discussion

Research on religious social services has treated size as the main constraint on what congregations can do. Our findings suggest that how a congregation uses its building matters too. Hosting another congregation increases the number of programs a congregation runs, and the increase is largest where capacity would otherwise be lowest. For a small congregation, opening the building to others appears to be a route to a level of service activity usually seen only in much larger ones.

We attribute this effect to slack resources. Hosting turns unused space into an active asset and builds the practical routines that service programs need. Once a congregation has learned to share its building on Sunday afternoon, it can share it with a pantry on Tuesday morning.

This account extends the literature in a direction that earlier studies have pointed to without pursuing. Work on immigrant congregations has shown what guests gain from a shared building. Our results show that hosts gain as well. They also suggest that the strong relationship between size and service activity reported in national studies (Chaves 2004; Chaves and Tsitsos 2001) may partly reflect what congregations are able to do with their space and not only how many people they have.

The findings have practical implications. Denominational bodies often treat building sharing as a stopgap for congregations in decline, and city agencies rarely consider it at all. Our results indicate that it is an effective way to expand social services at little cost. Denominational officials should encourage small congregations with underused buildings to take in other congregations, and public agencies that contract with faith-based providers should look first to buildings already shared.

This study has limitations. The data come from one city with an unusual property market, and each congregation is represented by a single informant. Future research should examine whether the pattern holds elsewhere and should follow congregations as they begin and end sharing arrangements.

Even so, the results make clear that shared buildings are more than a real estate arrangement. When congregations live under one roof, they do more for the people around them, and the smallest among them gain the most.

#### References

Ammerman, Nancy Tatom. 2005. *Pillars of Faith: American Congregations and Their Partners*. Berkeley: University of California Press.

Chaves, Mark. 2004. *Congregations in America*. Cambridge, MA: Harvard University Press.

Chaves, Mark, and Alison J. Eagle. 2016. “Congregations and Social Services: An Update from the Third Wave of the National Congregations Study.” *Religions* 7(5):55.

Chaves, Mark, and William Tsitsos. 2001. “Congregations and Social Services: What They Do, How They Do It, and with Whom.” *Nonprofit and Voluntary Sector Quarterly* 30(4):660–83.

Cnaan, Ram A., Stephanie C. Boddie, Femida Handy, Gaynor Yancey, and Richard Schneider. 2002. *The Invisible Caring Hand: American Congregations and the Provision of Welfare*. New York: New York University Press.

Cyert, Richard M., and James G. March. 1963. *A Behavioral Theory of the Firm*. Englewood Cliffs, NJ: Prentice-Hall.

Ebaugh, Helen Rose, and Janet Saltzman Chafetz. 2000. *Religion and the New Immigrants: Continuities and Adaptations in Immigrant Congregations*. Walnut Creek, CA: AltaMira Press.

Fulton, Brad R. 2016. “Trends in Addressing Social Needs: A Longitudinal Study of Congregation-Based Service Provision and Political Participation.” *Religions* 7(5):51.

Tsitsos, William. 2003. “Race Differences in Congregational Social Service Activity.” *Journal for the Scientific Study of Religion* 42(2):205–15.

Warner, R. Stephen, and Judith G. Wittner, eds. 1998. *Gatherings in Diaspora: Religious Communities and the New Immigration*. Philadelphia: Temple University Press.

Table 1. Descriptive Statistics, New York City Congregations, 2024 (N = 321)

|                                          | Mean or % | SD   |
|------------------------------------------|-----------|------|
| Number of social service programs (0–14) | 3.33      | 2.66 |
| Hosts another congregation (%)           | 30.5      |      |
| Owns building (%)                        | 67.3      |      |
| Weekly attendance (hundreds)             | 1.48      | 2.10 |
| Adult attenders born outside U.S. (%)    | 39.3      | 24.6 |
| Community district poverty rate (%)      | 19.4      | 8.4  |
| *Religious tradition (%)*                |           |      |
| Roman Catholic                           | 9.0       |      |
| Mainline Protestant                      | 15.9      |      |
| Black Protestant                         | 24.0      |      |
| Evangelical or Pentecostal               | 28.0      |      |
| Jewish                                   | 12.8      |      |
| Muslim                                   | 4.0       |      |
| Other                                    | 6.2       |      |
| *Borough (%)*                            |           |      |
| Manhattan                                | 15.6      |      |
| Bronx                                    | 21.8      |      |
| Brooklyn                                 | 36.1      |      |
| Queens                                   | 20.6      |      |
| Staten Island                            | 5.9       |      |

*Note:* Percentages may not sum to 100 because of rounding.

Table 2. OLS Regression of Number of Social Service Programs on Hosting and Controls

|                                                         | Coefficient | SE     |
|---------------------------------------------------------|-------------|--------|
| Hosts another congregation                              | 1.29\*\*\*  | (0.28) |
| Weekly attendance (hundreds)                            | 0.49\*\*\*  | (0.08) |
| Attenders born outside U.S. (tens of percentage points) | −0.12       | (0.07) |
| District poverty rate (tens of percentage points)       | 0.22        | (0.18) |
| *Religious tradition (ref. mainline Protestant)*        |             |        |
| Roman Catholic                                          | 0.87        | (0.66) |
| Black Protestant                                        | −0.10       | (0.41) |
| Evangelical or Pentecostal                              | −0.62       | (0.51) |
| Jewish                                                  | −0.01       | (0.48) |
| Muslim                                                  | −0.28       | (0.84) |
| Other                                                   | −0.53       | (0.62) |
| *Borough (ref. Brooklyn)*                               |             |        |
| Manhattan                                               | 0.11        | (0.38) |
| Bronx                                                   | 0.18        | (0.36) |
| Queens                                                  | 0.06        | (0.36) |
| Staten Island                                           | −0.79       | (0.56) |
| Constant                                                | 2.37\*\*\*  | (0.54) |
| *R*²                                                    | 0.36        |        |
| N                                                       | 321         |        |

*Note:* Standard errors in parentheses. \* p \< .05; \*\* p \< .01; \*\*\* p \< .001 (two-tailed tests).

## RUS\_author\_guidelines.pdf

[Open the file](inputs/RUS_author_guidelines.pdf) · PDF, 65 KB

```
Religion and Urban Society · Guidelines for Authors · January 2026
Page 1
Religion and Urban Society
Guidelines for Authors · revised January 2026
Manuscript types
•  Articles: up to 9,000 words. Research notes: up to 4,000 words. Book reviews: up to 1,200 words, by
invitation.
•  Word limits take in the abstract, text, notes, and references. Tables and figures are not counted.
•  Research notes may have no more than three tables and figures combined.
Preparing the manuscript
•  Word document (.docx), 12-point Times New Roman, double-spaced, one-inch margins, pages numbered.
References are double-spaced. Tables may be single-spaced.
•  Order: title, abstract (150 words or fewer), three to six keywords, text, references, tables. Put each table on
its own page at the end and refer to it by number in the text.
•  Follow the current ASA Style Guide for citations and references. Every work cited must be in the reference
list and every work listed must be cited.
•  Review is double-anonymous. Remove names, institutions, and named centers from the manuscript.
Acknowledgments, funding, and data availability statements are collected at acceptance and should not
be included.
Reporting quantitative results
•  Report the number of cases for every model. Account for cases lost to missing data.
•  For survey data, give the field dates, mode, sampling design, and an AAPOR-defined response rate,
naming the rate used.
•  Give standard errors or confidence intervals for all estimates. Use * p < .05, ** p < .01, *** p < .001,
two-tailed. Do not use p < .10.
•  For nonlinear models, give at least one result in the units of the outcome.
•  Two decimal places are enough for most estimates.
•  Tables should be built with the word processor’s table tool and be readable without the text. Do not paste
in software output or images.
Revised manuscripts
•  Send two Word files: (1) a clean, anonymous copy of the full revised manuscript, with no tracked changes
or highlighting; and (2) a response to reviewers.
•  The response should take each comment in order, under the reviewer’s number, and say what was done
and where in the revised manuscript (page or section). Where advice was not followed, say why. Quote
or briefly restate each comment so the document can be read alone.
•  The response may be sent to reviewers. Keep it anonymous too.
•  Keep the manuscript number on both files.
Questions about format: Maxine Gibson, Managing Editor.
```

## nycbs2024\_congregations.csv

[Open the file](inputs/nycbs2024_congregations.csv) · CSV table, 31 KB

| caseid | intdate | mode | informant | intlang | borough | cd | cd\_pov | trad | founded | tenure | host | n\_hosted | attend | trend | income |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 2024-10-08 | 2 | 1 | 1 | 1 | 101 | 8 | 4 | 2001 | 2 | -1 | -1 | 12 | 3 | 19000 |
| 1005 | 2024-06-06 | 1 | 3 | 1 | 1 | 101 | 8 | 4 | 2000 | 4 | -1 | -1 | 170 | 3 | 180000 |
| 1006 | 2024-06-07 | 1 | 3 | 1 | 1 | 102 | 9 | 3 | 1939 | 2 | -1 | -1 | 45 | 3 | 78000 |
| 1007 | 2024-07-11 | 1 | 4 | 1 | 1 | 102 | 9 | 3 | 1944 | 1 | 0 | 0 | 35 | 2 | -9 |
| 1008 | 2024-04-17 | 1 | 1 | 1 | 1 | 102 | 9 | 3 | 1973 | 2 | -1 | -1 | 45 | 3 | 121000 |
| 1009 | 2024-06-13 | 2 | 4 | 1 | 1 | 102 | 9 | 2 | 1906 | 2 | -1 | -1 | 55 | 3 | -8 |
| 1011 | 2024-04-25 | 1 | 1 | 1 | 1 | 103 | 18 | 2 | 1912 | 1 | 0 | 0 | 90 | 3 | 270000 |
| 1013 | 2024-08-16 | 1 | 1 | 1 | 1 | 103 | 18 | 5 | 1977 | 1 | 0 | 0 | 90 | 3 | 200000 |
| 1014 | 2024-07-09 | 1 | 3 | 1 | 1 | 104 | 10 | 2 | 1884 | 1 | 1 | 1 | 35 | 3 | 150000 |
| 1015 | 2024-04-24 | 1 | 4 | 1 | 1 | 104 | 10 | 2 | 1892 | 1 | 1 | 2 | 40 | 3 | 78000 |
| 1017 | 2024-08-23 | 1 | 1 | 1 | 1 | 104 | 10 | 2 | 1921 | 1 | 1 | 1 | 30 | 3 | 220000 |
| 1018 | 2024-08-21 | 1 | 1 | 1 | 1 | 105 | 11 | 2 | 1903 | 1 | 1 | 1 | 130 | 2 | 1200000 |
| 1023 | 2024-10-03 | 1 | 1 | 1 | 1 | 105 | 11 | 7 | 1993 | 2 | -1 | -1 | 12 | 2 | 10000 |
| 1026 | 2024-10-22 | 1 | 1 | 4 | 1 | 105 | 11 | 4 | -8 | 2 | -1 | -1 | 15 | 2 | 57000 |
| 1027 | 2024-06-19 | 1 | 1 | 1 | 1 | 105 | 11 | 1 | 1937 | 1 | 0 | 0 | 550 | 3 | 1700000 |
| 1034 | 2024-03-22 | 1 | 1 | 1 | 1 | 105 | 11 | 4 | 1999 | 1 | 1 | 1 | 325 | 2 | 1200000 |
| 1040 | 2024-02-22 | 2 | 3 | 1 | 1 | 106 | 9 | 4 | 2005 | 1 | 0 | 0 | 20 | 2 | 44000 |
| 1042 | 2024-04-02 | 1 | 1 | 1 | 1 | 106 | 9 | 2 | 1900 | 1 | 0 | 0 | 200 | 3 | 420000 |
| 1047 | 2024-08-02 | 2 | 3 | 1 | 1 | 106 | 9 | 2 | 1898 | 1 | 1 | 1 | 350 | 2 | 990000 |
| 1050 | 2024-08-20 | 3 | 1 | 1 | 1 | 106 | 9 | 5 | 1981 | 2 | -1 | -1 | 120 | 1 | 141000 |
| 1051 | 2024-04-04 | 1 | 1 | 1 | 1 | 106 | 9 | 4 | 2015 | 1 | 1 | 1 | 110 | 3 | 240000 |
| 1052 | 2024-10-16 | 1 | 1 | 1 | 1 | 106 | 9 | 1 | 1933 | 1 | 0 | 0 | 375 | 3 | 450000 |
| 1053 | 2024-04-19 | 2 | 1 | 1 | 1 | 107 | 10 | 2 | 1878 | 1 | 0 | 0 | 60 | 3 | 300000 |
| 1054 | 2024-07-26 | 2 | 1 | 1 | 1 | 107 | 10 | 6 | 1976 | 3 | -1 | -1 | 180 | 2 | 129000 |
| 1055 | 2024-08-02 | 1 | 4 | 1 | 1 | 108 | 7 | 3 | 1963 | 1 | 1 | 2 | 60 | 3 | 220000 |
| 1058 | 2024-02-27 | 2 | 2 | 1 | 1 | 108 | 7 | 4 | 1988 | 3 | -1 | -1 | 45 | 3 | 141000 |
| 1059 | 2024-05-07 | 1 | 2 | 1 | 1 | 108 | 7 | 2 | 1882 | 1 | 0 | 0 | 140 | -8 | 440000 |
| 1060 | 2024-02-29 | 1 | 1 | 4 | 1 | 108 | 7 | 4 | 1949 | 2 | -1 | -1 | 40 | 3 | 74000 |
| 1063 | 2024-04-26 | 2 | 1 | 2 | 1 | 109 | 24 | 4 | 2018 | 1 | 0 | 0 | 12 | 3 | 37000 |
| 1066 | 2024-10-18 | 1 | 1 | 1 | 1 | 109 | 24 | 3 | 1916 | 1 | 0 | 0 | 90 | 3 | 240000 |
| 1068 | 2024-03-22 | 1 | 1 | 1 | 1 | 109 | 24 | 3 | 1979 | 1 | 0 | 0 | 35 | 1 | 49000 |
| 1072 | 2024-04-25 | 3 | 3 | 1 | 1 | 109 | 24 | 3 | 1976 | 3 | -1 | -1 | 25 | 3 | 40000 |
| 1080 | 2024-04-05 | 1 | 2 | 4 | 1 | 109 | 24 | 1 | 1938 | 1 | 0 | 0 | 1100 | 2 | 5700000 |
| 1081 | 2024-09-19 | 1 | 1 | 1 | 1 | 109 | 24 | 3 | 1926 | 3 | -1 | -1 | 50 | 3 | 126000 |
| 1082 | 2024-10-25 | 2 | 2 | 1 | 1 | 109 | 24 | 2 | 1912 | 1 | 1 | 2 | 70 | 3 | 340000 |
| 1084 | 2024-09-06 | 1 | 1 | 1 | 1 | 109 | 24 | 2 | 1881 | 1 | 1 | 2 | 180 | 2 | 640000 |
| 1085 | 2024-06-14 | 1 | 1 | 1 | 1 | 110 | 24 | 3 | 1931 | 1 | 1 | 1 | 95 | 3 | 320000 |
| 1087 | 2024-09-19 | 1 | 1 | 1 | 1 | 110 | 24 | 1 | 1896 | 1 | 1 | 1 | 1150 | 3 | -8 |
| 1088 | 2024-08-15 | 1 | 4 | 1 | 1 | 110 | 24 | 3 | 1970 | 4 | -1 | -1 | 75 | 2 | -8 |
| 1090 | 2024-03-04 | 3 | 1 | 4 | 1 | 110 | 24 | 4 | 1980 | 3 | -1 | -1 | 50 | 1 | 56000 |
| 1091 | 2024-07-25 | 1 | 2 | 1 | 1 | 110 | 24 | 3 | 1959 | 1 | 0 | 0 | 45 | 2 | -9 |
| 1092 | 2024-11-05 | 1 | 2 | 2 | 1 | 110 | 24 | 4 | 1960 | 1 | 0 | 0 | 85 | 3 | 180000 |
| 1093 | 2024-08-29 | 1 | 1 | 1 | 1 | 110 | 24 | 7 | 1965 | 1 | 0 | 0 | 45 | 2 | 300000 |
| 1094 | 2024-04-11 | 1 | 1 | 1 | 1 | 111 | 30 | 4 | 1960 | 1 | 0 | 0 | 200 | 3 | 420000 |
| 1096 | 2024-10-03 | 2 | 3 | 1 | 1 | 111 | 30 | 3 | 1963 | 1 | 0 | 0 | 80 | 3 | 330000 |
| 1097 | 2024-07-15 | 1 | 4 | 1 | 1 | 111 | 30 | 4 | 1952 | 2 | -1 | -1 | 85 | 2 | 41000 |
| 1099 | 2024-05-03 | 2 | 3 | 1 | 1 | 111 | 30 | 5 | 1972 | 1 | 0 | 0 | 80 | 2 | 280000 |
| 1100 | 2024-08-23 | 2 | 3 | 1 | 1 | 111 | 30 | 2 | 1887 | 1 | 1 | 1 | 35 | 3 | 77000 |
| 1105 | 2024-03-14 | 3 | 3 | 1 | 1 | 111 | 30 | 4 | 1979 | 3 | -1 | -1 | 55 | 1 | 160000 |
| 1107 | 2024-09-17 | 2 | 1 | 2 | 1 | 111 | 30 | 4 | 1979 | 1 | 0 | 0 | 120 | 3 | 138000 |
| 1110 | 2024-06-25 | 1 | 1 | 1 | 1 | 112 | 19 | 3 | 1950 | 1 | 0 | 0 | 70 | 2 | 260000 |
| 1111 | 2024-03-01 | 1 | 3 | 1 | 2 | 201 | 39 | 1 | 1917 | 1 | 1 | 1 | 425 | 3 | 1400000 |
| 1115 | 2024-11-07 | 2 | 2 | 1 | 2 | 201 | 39 | 1 | 1912 | 1 | 1 | 1 | 225 | 2 | -8 |
| 1117 | 2024-09-12 | 1 | 2 | 1 | 2 | 201 | 39 | 4 | 2009 | 3 | -1 | -1 | 40 | 3 | 42000 |
| 1118 | 2024-09-19 | 2 | 2 | 1 | 2 | 201 | 39 | 2 | 1864 | 1 | 1 | 2 | 110 | 2 | 1200000 |
| 1119 | 2024-08-14 | 1 | 3 | 1 | 2 | 201 | 39 | 7 | 1981 | 2 | -1 | -1 | 30 | 2 | 61000 |
| 1120 | 2024-03-20 | 2 | 2 | 1 | 2 | 201 | 39 | 3 | 1932 | 1 | 1 | 1 | 45 | 2 | 170000 |
| 1122 | 2024-03-08 | 1 | 1 | 1 | 2 | 202 | 38 | 7 | 1963 | 1 | 1 | 1 | 70 | 3 | -8 |
| 1124 | 2024-06-21 | 2 | 3 | 2 | 2 | 202 | 38 | 4 | 1992 | 2 | -1 | -1 | 45 | 2 | 54000 |

… (275 more rows and more columns in the original file)

## rus\_v1\_models.do

[Open the file](inputs/rus_v1_models.do) · DO file, 1 KB

```
* rus_v1_models.do
* Under One Roof - models as submitted to RUS, Feb 2026
* BR 2/11/26   data: nycbs2024_congregations.csv (codebook v1.2)
* Stata 18

version 18
clear all
import delimited using "nycbs2024_congregations.csv", clear varnames(1)

* --- missing codes ---
mvdecode attend trend pct_fb income seats founded, mv(-8 -9)
* seats is -1 for non-owners
replace seats = . if seats == -1

* --- outcome: 14 D1 items ---
egen nprog = rowtotal(pr01-pr14)

* --- hosting: C4 only asked of owners, non-owners set to 0 ---
gen hosts = host
replace hosts = 0 if host == -1
gen owns = tenure == 1

* --- controls ---
gen att100 = attend/100
gen fb10   = pct_fb/10
gen pov10  = cd_pov/10
* income: 32 DK/RF, left out for now

* --- Table 1 ---
quietly regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough
gen byte insamp = e(sample)
summarize nprog hosts owns attend att100 pct_fb cd_pov if insamp, detail
tab1 trad borough if insamp

* --- Table 2 ---
regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough

* --- H2: split at 100 ---
regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough if attend < 100
regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough if attend >= 100 & !missing(attend)

* tenure, n_hosted, trend, seats not used in this version
```
