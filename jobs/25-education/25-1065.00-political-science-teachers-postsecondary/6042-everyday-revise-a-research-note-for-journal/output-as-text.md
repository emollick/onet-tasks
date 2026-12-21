# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## contest\_models\_revision.py

[Open the file](output/contest_models_revision.py) · Python code, 8 KB

```
# contest_models_revision.py
# Produces Table 1, Table 2, Figure 1 and the in-text figures of the revised manuscript.
# Replaces contest_models.py (July 2026). Same data file, codebook v2.1.
# Needs pandas, numpy, scipy, statsmodels, matplotlib.
# Run from the folder holding board_seats_2015_2025.csv, or pass its path as an argument.

import sys
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "board_seats_2015_2025.csv")

# ---- recodes ----
d["contested"] = (d.n_cands >= 2).astype(int)      # two or more printed names
d["no_cand"] = (d.n_cands == 0).astype(int)        # no printed name
d["one_cand"] = (d.n_cands == 1).astype(int)
d["open_seat"] = (d.incumb == "N").astype(int)     # E and A both count as sitting members
d["log2_reg"] = np.log2(d.reg_voters)              # one unit = a doubling
CLASSES = ["RF", "CM", "WS", "PR", "HD", "LB"]
pct = lambda s: (100 * s).round(1)

# ---- Table 1: class of district by what was on the ballot, all 1,514 seats ----
shares = ["no_cand", "one_cand", "contested", "open_seat"]
t1 = d.groupby("dtype")[shares].mean().loc[CLASSES]
t1.loc["All"] = d[shares].mean()
t1 = pct(t1)
t1.insert(0, "seats", d.groupby("dtype").size().reindex(CLASSES + ["All"]).fillna(len(d)).astype(int))
t1.insert(0, "districts", d.groupby("dtype").district_id.nunique().reindex(CLASSES + ["All"])
          .fillna(d.district_id.nunique()).astype(int))
print("TABLE 1\n", t1, "\n")

# ---- Table 2: logits, average marginal effects, SEs clustered by district ----
BASE = "contested ~ open_seat + log2_reg + own_measure + C(dtype, Treatment('RF'))"
FULL = BASE + " + unexpired + C(year) + C(county)"


def fit(formula, data):
    # cluster-robust covariance with statsmodels' default small-sample factor
    return smf.logit(formula, data).fit(disp=0, maxiter=200, cov_type="cluster",
                                        cov_kwds={"groups": data.district_id})


def design(m, **to):
    """The estimation sample's design matrix, with the named variables changed for every seat."""
    X = pd.DataFrame(m.model.exog, columns=m.params.index)
    for var, value in to.items():
        if var == "dtype":          # move the whole class variable: clear every class, then set one
            for c in CLASSES[1:]:
                X[f"C(dtype, Treatment('RF'))[T.{c}]"] = float(c == value)
        else:
            X[var] = value
    return X.values


def mean_p(m, **to):
    """Average predicted probability over the seats, and its gradient in the coefficients."""
    X = design(m, **to)
    p = 1 / (1 + np.exp(-X @ m.params.values))
    return p.mean(), (X * (p * (1 - p))[:, None]).mean(0)


def contrast(m, var, hi, lo):
    """Discrete change: every seat set to hi, minus every seat set to lo, others as observed."""
    p1, g1 = mean_p(m, **{var: hi})
    p0, g0 = mean_p(m, **{var: lo})
    return p1 - p0, np.sqrt((g1 - g0) @ m.cov_params().values @ (g1 - g0))


def slope(m, var):
    """Average derivative of the probability in a continuous variable."""
    X = design(m)
    b = m.params.values
    k = list(m.params.index).index(var)
    p = 1 / (1 + np.exp(-X @ b))
    w = p * (1 - p)
    g = (X * (w * (1 - 2 * p) * b[k])[:, None]).mean(0)
    g[k] += w.mean()
    return w.mean() * b[k], np.sqrt(g @ m.cov_params().values @ g)


def ames(m):
    lr = m.model.exog[:, list(m.params.index).index("log2_reg")]
    r = {"open_seat": contrast(m, "open_seat", 1, 0),
         "log2_reg": slope(m, "log2_reg"),
         "log2_reg (+1 exactly)": contrast(m, "log2_reg", lr + 1, lr),
         "own_measure": contrast(m, "own_measure", 1, 0)}
    if "unexpired" in m.params.index:
        r["unexpired"] = contrast(m, "unexpired", 1, 0)
    for c in CLASSES[1:]:       # whole class variable moves, from rural fire to class c
        r[c] = contrast(m, "dtype", c, "RF")
    t = pd.DataFrame(r, index=["ame", "se"]).T
    t["p"] = 2 * norm.sf((t.ame / t.se).abs())
    t["lo"], t["hi"] = t.ame - norm.ppf(.975) * t.se, t.ame + norm.ppf(.975) * t.se
    return t


x = d.dropna(subset=["log2_reg"]).copy()           # 19 seats without a voter count drop out
y = x[x.n_cands > 0].copy()                        # column 3: seats with a printed name
m1, m2, m3 = fit(BASE, x), fit(FULL, x), fit(FULL, y)
for name, m, data in [("1", m1, x), ("2 (main)", m2, x), ("3", m3, y)]:
    print(f"TABLE 2, COLUMN {name}:  N = {int(m.nobs)}, clusters = {data.district_id.nunique()},"
          f" logL = {m.llf:.1f}, pseudo R2 = {m.prsquared:.3f},"
          f" mean contested = {data.contested.mean():.3f}")
    print(ames(m).round(4), "\n")


def joint(m, stem):
    k = [i for i, n in enumerate(m.params.index) if n.startswith(stem)]
    w = m.wald_test(np.eye(len(m.params))[k], scalar=True)
    return f"chi2({len(k)}) = {float(w.statistic):.2f}, p = {float(w.pvalue):.3f}"


print("Column 2 joint tests: class", joint(m2, "C(dtype"), "| year", joint(m2, "C(year"),
      "| county", joint(m2, "C(county"), "\n")

# ---- Figure 1: predicted probability by registered voters, column 2 ----
grid = np.geomspace(100, 10000, 60)


def curve(open_seat, voters):
    out = []
    for v in voters:
        p, g = mean_p(m2, open_seat=open_seat, log2_reg=np.log2(v))
        se = np.sqrt(g @ m2.cov_params().values @ g) / (p * (1 - p))   # delta method, logit scale
        L = np.log(p / (1 - p))
        out.append([v, p] + [1 / (1 + np.exp(-(L + s * norm.ppf(.975) * se))) for s in (-1, 1)])
    return pd.DataFrame(out, columns=["voters", "p", "lo", "hi"])


op, inc = curve(1, grid), curve(0, grid)
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman"],
                     "font.size": 11})
fig, ax = plt.subplots(figsize=(6, 3.7))
for c, col, ls, mk, shade in [(op, "black", "-", "o", "0.80"), (inc, "0.35", "--", "s", "0.88")]:
    ax.fill_between(c.voters, 100 * c.lo, 100 * c.hi, color=shade, lw=0)
    ax.plot(c.voters, 100 * c.p, color=col, ls=ls, lw=1.8, marker=mk, markevery=(4, 10), ms=5)
ax.set_xscale("log")
ticks = [100, 200, 500, 1000, 2000, 5000, 10000]
ax.set_xticks(ticks, [f"{t:,}" for t in ticks])
ax.minorticks_off()
ax.set_xlim(100, 10000)
ax.set_ylim(0, 80)
ax.set_xlabel("Registered voters in the district (log scale)")
ax.set_ylabel("Predicted probability\nof a contest (%)")
ax.text(1050, 48, "Open seat", ha="right")
ax.text(3000, 7.5, "Sitting member filed", ha="left")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("figure1_revised.png", dpi=600, metadata={"Software": None})
key = [100, 200, 500, 1000, 5000, 10000]
print("FIGURE 1 open\n", curve(1, key).round(3), "\nFIGURE 1 sitting member\n", curve(0, key).round(3), "\n")

# ---- figures quoted in the text ----
tab = lambda by, data=d: data.groupby(by, observed=False)[["no_cand", "one_cand", "contested"]].agg(["sum", "mean"]).round(3).assign(seats=data.groupby(by, observed=False).size())
d["size"] = pd.cut(d.reg_voters, [0, 499, 1999, 4999, np.inf],
                   labels=["<500", "500-1,999", "2,000-4,999", "5,000+"])
for by in ["year", "open_seat", "incumb", "unexpired", "own_measure", "size"]:
    print(tab(by), "\n")
print("OPEN SEATS BY SIZE\n", tab("size", d[d.open_seat == 1]), "\n")
print("OPEN SEATS BY CLASS\n", tab("dtype", d[d.open_seat == 1]), "\n")
print("OUTCOME BY PRINTED NAMES (B ballot, W write-in, V appointed)\n", pd.crosstab(d.n_cands, d.outcome), "\n")
print("SEATS WITH NO CANDIDATE: districts", d[d.no_cand == 1].district_id.nunique(), "\n")
print("OPEN, BY UNEXPIRED\n", d.groupby("unexpired").open_seat.agg(["sum", "mean"]).round(3), "\n")
print("19 DROPPED SEATS\n", d[d.reg_voters.isna()][["contested", "no_cand", "open_seat"]].sum(), "\n")
print("REGISTERED VOTERS\n", d.reg_voters.describe().round(1))
```

## Response\_to\_Reviewers\_WJLP-26-0143.docx

[Open the file](output/Response_to_Reviewers_WJLP-26-0143.docx) · Word document, 41 KB

WJLP-26-0143, “Running Unopposed: Contestation in Special District Board Elections in Eastern Oregon, 2015–2025”

We thank the editor and both reviewers. The comments changed the paper. Clustering the standard errors removed one of our three findings, and separating the seats with no candidate changed what we say about open seats. The models have been rerun, both tables and the figure are new, and the abstract and conclusion have been rewritten. We did not take up two requests, Reviewer 1’s point 6 and Reviewer 2’s point 6, and we explain why below. Comments are summarized in italics under their original numbers.

#### Editor’s three points

**Editor, 1. Standard errors (Reviewer 1, point 1).** *The submitted model treated the seats as independent observations.*

All models now have standard errors clustered by district (104 clusters), and the main model adds election-year and county fixed effects. The open-seat and size results hold. The levy and bond result does not.

**Where:** Setting, Data and Measures, last paragraph; Table 2; Results, “Models of Contestation.”

**Editor, 2. Causal reading of the levy and bond result (Reviewer 1, point 5).** *The result should not be read as causal.*

The causal language is gone, and so is the finding. In the main model the difference is 5.0 percentage points with a standard error of 3.6 (*p* = .165). The Results section says that the expectation is not supported. The result no longer appears in the abstract or the conclusion, and the advice to go to the voters more often has been deleted.

**Where:** Abstract; Introduction, third paragraph; Why Board Seats Go Uncontested, last paragraph; Results, “Models of Contestation”; Discussion and Conclusion.

**Editor, 3. Seats with no candidate (Reviewer 2, point 1).** *Seats with no candidate need separate treatment.*

They are now reported separately throughout. There are 206, or 13.6 percent of all seats, and all of them are open seats. Table 1 gives the percentage by class of district, a new subsection describes where they are and how they were filled, and the model is rerun without them.

**Where:** Abstract; Table 1; Results, “Seats with No Candidate”; Table 2, Column 3; Discussion and Conclusion, second and third paragraphs.

#### Reviewer 1

**1. Standard errors and fixed effects.** *The same 104 districts appear in all six elections, so errors should be clustered by district. Election-year and county fixed effects are also wanted.*

Done. Column 1 of Table 2 is the submitted model with clustered errors. Column 2, now our main model, adds both sets of fixed effects and an indicator for unexpired terms.

Open seats and district size are significant at the .01 level in every column. The district measure is not significant in any. In the submitted version its coefficient had *p* = .035. In the same model with clustered errors the coefficient has *p* = .080 and its average marginal effect *p* = .106, so clustering alone is enough to overturn the result. With the fixed effects added, the marginal effect has *p* = .165.

One class of district also changed. We had written that no class differed significantly from rural fire. In Column 2 library seats are 9.3 points more likely to be contested (*p* = .025). The estimate is not significant in Column 3 (*p* = .061) and rests on seven districts, so we report it and put little weight on it.

**Where:** Setting, Data and Measures, last paragraph; Table 2; Results, “Models of Contestation.”

**2. Odds ratios.** *Odds ratios were read as if they were ratios of probabilities. Average marginal effects with standard errors are wanted, and results in percentage points, in the abstract as well.*

The reviewer is right, and the old wording overstated the results. Table 2 now reports average marginal effects with standard errors, and all results are in percentage points. “More than three and a half times as likely” is now 19.0 points, and “39 percent more likely” is now about 5 points for each doubling of registered voters. No odds ratios remain.

**Where:** Abstract; Table 2; Results, “Models of Contestation.”

**3. The missing 19 seats.** *Table 1 has 1,514 seats and Table 2 has 1,495.*

The clerks in Grant and Harney counties could not supply 2015 registration counts for seven districts. Those districts had 19 seats on the ballot that year. The seats stay in the descriptive figures and drop out of the models, and the text now says so.

**Where:** Setting, Data and Measures, fourth paragraph; Table 2, row for N.

**4. Unexpired terms.** *Are these races in the data, how many are there, and do they behave differently?*

They are in the data: 146 of the 1,514 seats. They were contested somewhat more often than full terms (21.9 against 18.1 percent) and also went without a candidate more often (19.2 against 13.0 percent). They were more often open (42.5 against 32.7 percent). In the main model the difference in contestation is 2.2 points with a standard error of 3.2, which is not significant.

**Where:** Setting, Data and Measures, second and third paragraphs; Table 2, row for unexpired term; Results, “Models of Contestation,” second paragraph from the end.

**5. Causal language.** *Phrases such as “draws candidates” and “wakes up the electorate” claim too much, whatever happens to the estimate. The advice that districts go to voters more often should go.*

We agree. All of these phrases are gone, and so is the advice. The paper now says that a board in a dispute over money may both refer a levy and attract challengers, and that our data cannot separate the two. The raw difference (27.4 against 17.1 percent) is still given, followed by the model estimate and its 95 percent confidence interval of −2.0 to 12.0 points. We describe the open-seat and size results as associations too, and the limits paragraph adds that whether a seat is open may depend on the competition a member expects.

**Where:** Why Board Seats Go Uncontested, last paragraph; Results, “Models of Contestation”; Discussion and Conclusion, last paragraph.

**6. Extending the data beyond eight counties.** *Could the data be extended to the rest of Oregon, or to a few counties west of the Cascades?*

We have not done this. The filing lists were collected by hand, county by county, and eight counties took most of two summers. We have no data for other counties and could not collect them within the revision period. The paper’s claim is about eastern Oregon, and we now say so in the introduction and the conclusion. The limits paragraph says that the findings may not travel west of the Cascades.

**Where:** Introduction, third paragraph; Discussion and Conclusion, last paragraph.

#### Reviewer 2

**1. Seats with no candidate.** *One name and no name are different things. How many seats had no candidate, in which kinds of districts, and who ends up in them? Report them separately and rerun the model without them.*

This comment changed the argument of the paper. The answers are as follows.

*How many.* 206 seats, 13.6 percent of the total and 40.4 percent of the 510 open seats. A sitting member who files is on the ballot, so every seat with no candidate is an open seat.

*Which districts.* Mostly small ones. Below 500 registered voters, 60.2 percent of open seats had no candidate and 16.0 percent were contested. At 2,000 or more, the figures were 13.8 and 50.4 percent. Water and sanitary districts account for 84 of the 206.

*Who ends up in them.* A write-in winner took 153 of the seats (74.3 percent). The other 53 were filled by appointment, because nobody was elected or the winner declined.

*The model without them.* The open-seat difference rises from 19.0 to 35.2 points (Table 2, Column 3). We caution readers about this. The seats removed are all open and all uncontested, so the estimate rises by construction. It describes competition once someone has filed.

The reviewer’s suspicion about “others step forward” was correct. It holds in larger districts and is wrong in the smallest ones. The sentence has been replaced, and the abstract and conclusion now make this distinction.

**Where:** Abstract; Table 1; Results, “Seats with No Candidate”; Table 2, Column 3, and the text on it; Discussion and Conclusion, second and third paragraphs.

**2. Literature.** *The note should engage Wrighton and Squire (1997), Squire (2000) and Mullin (2009).*

All three are now discussed in a new paragraph and added to the references. The two studies of legislatures concern partisan offices that people want. Ours have no party to recruit candidates and hardly any pay, and that is the gap the note addresses. Mullin’s conditional answer about specialized government is our reason for reporting by class of district. The conclusion returns to both points.

**Where:** Introduction, second paragraph; Why Board Seats Go Uncontested, first paragraph; Discussion and Conclusion, third paragraph; References.

**3. Appointed members.** *Are members who were appointed to a vacancy and then file counted as incumbents?*

Yes. They hold the seat and file from it, so we count them as sitting members, and the measures section now says so. The two groups are close: 15.2 percent of seats were contested where an appointed member filed (31 of 204) and 12.4 percent where an elected member did (99 of 800). Both are far below the 29.2 percent for open seats. The text now refers to “a sitting member” where this matters.

**Where:** Setting, Data and Measures, third paragraph; note to Table 1.

**4. Table 1 and Figure 1.** *A table by class of district would be more useful, and a figure showing the probability of a contest by district size for open seats and for seats with an incumbent.*

Both are replaced as suggested. Table 1 now shows, for each class, the districts, the seats, the percentages with no candidate, one candidate and two or more, and the percentage open. Figure 1 plots the predicted probability of a contest from 100 to 10,000 registered voters for the two kinds of seat, with 95 percent intervals. The old Table 1 and the year-by-year figures are now sentences in the text.

**Where:** Table 1; Figure 1; Setting, Data and Measures, fourth paragraph; Results, first paragraph.

**5. “Democratic deficit,” “unaccountable,” term limits and consolidation.** *These are asserted, not shown. Term limits look like a poor idea if small districts cannot fill the seats they have.*

The reviewer is right. Our evidence is about who files, not how boards perform. All four have been removed, from the abstract as well as the conclusion. The paper now says that voters seldom have a choice and that some boards cannot fill every seat from the names on the ballot. It makes no recommendations.

**Where:** Abstract; Discussion and Conclusion.

**6. Party registration and occupation.** *Can these be added for the people who run?*

We cannot add them. The offices are nonpartisan, and the filing lists we worked from do not show party. We recorded the number of names on the ballot and not the names themselves, so we cannot match candidates to the voter file or look up occupations. It is a good question. We name it as a limit of the data and list it among the questions for later interviews.

**Where:** Discussion and Conclusion, last paragraph.

## Running\_Unopposed\_revised.docx

[Open the file](output/Running_Unopposed_revised.docx) · Word document, 297 KB

*Research note. Manuscript prepared for anonymous review.*

#### Abstract

Special districts are the most numerous form of local government in the United States, yet little is known about whether their voters have a choice of board member. Using an original record of 1,514 board seats in 104 special districts across eight eastern Oregon counties, we show that between 2015 and 2025 only 18.4 percent of seats drew two or more candidates. Another 68.0 percent had one name on the ballot, and 13.6 percent had none. In logit models, open seats are 19.0 percentage points more likely to be contested than seats for which a sitting member filed, and contestation rises by about 5 points with each doubling of registered voters. Open seats are also where candidates run out: in districts with fewer than 500 registered voters, 60.2 percent of them had no candidate. Many small districts in this region lack not only contests but candidates.

**Keywords:** special districts; local elections; uncontested seats; rural politics; Oregon

#### Introduction

In May of every odd-numbered year, voters across eastern Oregon receive a mailed ballot listing the boards that run their fire stations, cemeteries, clinics, swimming pools, libraries and water systems. For most of these offices the ballot offers one name. For some it offers none. The people elected, or appointed when nobody is elected, set property tax rates, hire fire chiefs and clinic administrators, and decide whether to ask voters for more money.

Special districts are the most numerous kind of local government in the country: the 2017 Census of Governments counted 38,542 of them, more than municipalities and townships combined (U.S. Census Bureau 2019). Scholars have asked why they are formed (Burns 1994), what overlapping jurisdictions do to taxes and spending (Berry 2009), whether they govern differently from general-purpose governments (Mullin 2009), and who turns out when elections are held off the November calendar (Anzia 2014; Hajnal and Lewis 2003). Much less is known about a prior question: whether the voters who do turn out have a choice to make.

This note asks how often special district board seats are contested, how often they draw no candidate at all, and what distinguishes these seats from the rest. We answer with an original record of every board seat on the May ballot in 104 districts in eight eastern Oregon counties over six elections, and our claims are about that region. Contestation is rare. It is more common where the seat is open and where the district is larger. In the smallest districts, however, an open seat is more likely to draw no candidate than to be contested. We find no reliable association between contestation and a levy or bond on the same ballot.

#### Why Board Seats Go Uncontested

Most of what is known about uncontested seats comes from legislatures. Wrighton and Squire (1997) take a long view of the U.S. House seats that one major party left alone and show that challengers stay out where their prospects are poor. Squire (2000) compares state legislatures and ties uncontested seats to features of the legislature itself, including its professionalization, so what the office offers matters too. Both studies concern partisan offices that people want. On the boards studied here there is no party to recruit anyone and hardly any pay, and a seat can lack not just a challenger but a candidate. Nor should special districts be treated as one thing. Comparing water policy under special districts and general-purpose governments, Mullin (2009) concludes that whether specialized government makes a difference depends on how severe the problem is and on the institutions around it. We therefore describe contestation by class of district as well as overall.

Three expectations guide the analysis. The first concerns incumbency. Trounstine (2011) shows that incumbents in local office enjoy a real electoral advantage, and a would-be challenger who expects to lose has little reason to file. Where no sitting member files, that deterrent is gone. We expect open seats to be contested more often than seats in which a sitting member is running. An open seat is also one that somebody new must be willing to fill, however, and where few are willing it may draw nobody.

The second concerns scale. Oliver (2012) argues that the size of a jurisdiction shapes the character of its politics: in small places elections are often managerial affairs, settled by acquaintance and reputation and fought over little. The supply of candidates is also a matter of arithmetic. A cemetery district with two hundred registered voters must find three willing people, while a health district with ten thousand must find five. We expect contestation to rise with the number of registered voters.

The third concerns stakes. Board service is close to unpaid, and most boards do most of their work without public notice. A local option levy or a bond may be different. It puts the district in the voters’ pamphlet and may give residents a reason to form an opinion about the board. We expect seats to be contested more often when the district has its own measure on the same ballot. This is an expectation about association only. A board in the middle of a dispute over money may both refer a levy and attract challengers, and nothing in our data separates the two.

#### Setting, Data and Measures

Oregon holds regular elections for special district boards on the third Tuesday in May of odd-numbered years. Elections are nonpartisan and conducted entirely by mail. Members serve four-year staggered terms, and candidates in the districts studied here file for a numbered position, so that each seat is a separate race. Filing is inexpensive. A vacancy that arises in mid-term is filled by appointment until the next regular election, when the remainder of the term goes to the voters.

The data were collected by hand from county clerks’ filing lists and certified abstracts for the May elections of 2015, 2017, 2019, 2021, 2023 and 2025 in Baker, Grant, Harney, Malheur, Morrow, Umatilla, Union and Wallowa counties. They cover all 104 districts in six classes that had at least one board position on the ballot in each of the six elections: rural fire protection, cemetery maintenance, domestic water and sanitary, park and recreation, health, and library districts. Districts that cross county lines are assigned to the county with the most registered voters. The unit of analysis is the seat. There are 1,514, of which 146 were for the remainder of an unexpired term.

The dependent variable, *contested*, is coded 1 if two or more names were printed on the ballot for the position and 0 otherwise. Seats that were not contested are of two kinds, those with one printed name and those with none, and we report them separately. We call the second kind seats with no candidate. Write-in candidates are not counted in either case, and a candidate who withdrew after the ballots were printed is. *Open seat* is coded 1 if no sitting member filed for the position. Members who had been appointed to fill a vacancy count as sitting members, because they hold the seat and file from it. Seats for which an appointed member filed were contested 15.2 percent of the time (31 of 204), and seats for which a member elected to the seat filed, 12.4 percent (99 of 800). *Unexpired term* is coded 1 if the race was for the remainder of a term.

*District size* is the number of active registered voters in the district at the election, entered as a base-2 logarithm so that one unit is a doubling. *District measure* is coded 1 if the district had its own levy or bond on the same May ballot. Across all seats, 33.7 percent were open and 13.0 percent shared the ballot with a district measure. Registered voters ranged from 81 to 12,956, with a mean of 1,887.7 (*SD* = 2,368.8) and a median of 881. Clerks in Grant and Harney counties could not supply 2015 registration counts for seven districts. The 19 seats in those districts that year stay in the descriptive figures and drop out of the models, which therefore rest on 1,495 seats.

We estimate logit models and report average marginal effects, averaged over the seats as observed. The same districts appear in all six elections, most of them with two or more seats at a time, so standard errors are clustered by district (104 clusters). The main model includes fixed effects for election year and county.

#### Results

##### How Often Seats Are Contested

Competition for special district boards in eastern Oregon is the exception. Across six elections, 279 of 1,514 seats (18.4 percent) had two or more candidates on the ballot. Another 1,029 (68.0 percent) had one, and 206 (13.6 percent) had none. The share contested was 14.8 percent in 2015, 17.8 percent in 2017, 19.4 percent in 2019, 22.1 percent in 2021, 20.1 percent in 2023 and 16.4 percent in 2025. At no point did it reach one seat in four.

Table 1 shows how far this varies by class of district. More than a third of health and library seats were contested, but only about one in nine cemetery and water and sanitary seats. Much of the difference follows size. The median water and sanitary seat was in a district with 388 registered voters, the median health seat in one with 5,618.

Table 1. Candidates on the ballot by class of district, 2015–2025

| Class of district     | Districts | Seats | No candidate (%) | One candidate (%) | Two or more (%) | Open seats (%) |
|-----------------------|-----------|-------|------------------|-------------------|-----------------|----------------|
| Rural fire protection | 35        | 524   | 12.8             | 68.7              | 18.5            | 34.4           |
| Cemetery maintenance  | 23        | 238   | 14.3             | 74.8              | 10.9            | 34.0           |
| Water and sanitary    | 23        | 379   | 22.2             | 66.8              | 11.1            | 37.5           |
| Park and recreation   | 8         | 132   | 9.8              | 72.0              | 18.2            | 29.5           |
| Health                | 8         | 130   | 2.3              | 60.0              | 37.7            | 25.4           |
| Library               | 7         | 111   | 4.5              | 58.6              | 36.9            | 31.5           |
| All districts         | 104       | 1,514 | 13.6             | 68.0              | 18.4            | 33.7           |

Note: Unit of analysis is the board seat. Percentages are of all seats in the row. Candidates are names printed on the ballot; write-ins are not counted. An open seat is one for which no sitting member, elected or appointed, filed. The three candidate columns may not sum to 100.0 because of rounding.

##### Seats with No Candidate

The 206 seats with no candidate were spread over 82 of the 104 districts. All of them were open seats, since a sitting member who files appears on the ballot. Of the 510 open seats, 40.4 percent had no candidate, 30.4 percent had one and 29.2 percent were contested. Water and sanitary districts account for 84 of the 206, and 59.2 percent of their open seats drew nobody. The figure was 14.3 percent in library districts and 9.1 percent in health districts.

Size divides these seats sharply. In districts with fewer than 500 registered voters, 60.2 percent of open seats had no candidate and 16.0 percent were contested. In districts with 500 to 1,999, the figures were 39.0 and 28.0 percent. In districts with 2,000 or more they were 13.8 and 50.4 percent. When a sitting member steps aside in a larger district, others usually come forward. In the smallest districts, more often than not, nobody does.

Most seats with no candidate were still filled by election. A write-in candidate won and accepted the seat in 153 cases (74.3 percent). In the other 53 (25.7 percent) nobody was elected or the winner declined, and the board or the county appointed someone afterward.

##### Models of Contestation

Table 2 reports three logit models. Column 1 uses the basic set of variables. Column 2, our main model, adds the unexpired-term indicator and fixed effects for election year and county. Column 3 repeats it without the seats that had no candidate.

Table 2. Logit models of contested seats: average marginal effects

|                             | \(1\) Basic model | \(2\) Main model  | \(3\) Seats with at least one candidate |
|-----------------------------|-------------------|-------------------|-----------------------------------------|
| Open seat                   | 0.186\*\* (0.020) | 0.190\*\* (0.020) | 0.352\*\* (0.032)                       |
| Registered voters (log2)    | 0.043\*\* (0.013) | 0.050\*\* (0.011) | 0.038\*\* (0.013)                       |
| District measure            | 0.058 (0.036)     | 0.050 (0.036)     | 0.057 (0.039)                           |
| Unexpired term              |                   | 0.022 (0.032)     | 0.040 (0.036)                           |
| Cemetery                    | −0.056 (0.031)    | −0.047 (0.033)    | −0.056 (0.035)                          |
| Water and sanitary          | −0.020 (0.036)    | 0.005 (0.037)     | 0.023 (0.043)                           |
| Park and recreation         | −0.033 (0.048)    | −0.036 (0.036)    | −0.033 (0.041)                          |
| Health                      | 0.064 (0.091)     | 0.057 (0.073)     | 0.068 (0.083)                           |
| Library                     | 0.077 (0.054)     | 0.093\* (0.042)   | 0.100 (0.053)                           |
| Election-year fixed effects | No                | Yes               | Yes                                     |
| County fixed effects        | No                | Yes               | Yes                                     |
| Seats (N)                   | 1,495             | 1,495             | 1,291                                   |
| Districts (clusters)        | 104               | 104               | 104                                     |
| Log likelihood              | −625.4            | −609.8            | −535.5                                  |

Note: Dependent variable is 1 if two or more candidates were printed on the ballot. Cells are average marginal effects on the probability of a contest, averaged over the seats as observed, with standard errors clustered by district in parentheses. Effects are discrete changes from 0 to 1 for the yes/no variables and from rural fire protection, the reference class, for class of district. For registered voters the entry is the marginal effect of one unit of the base-2 logarithm, that is, of a doubling; computed instead as an exact one-unit change it is 0.047, 0.055 and 0.041. Significance tests are on the marginal effects. \* *p* \< .05, \*\* *p* \< .01, two-tailed.

The first expectation is supported. In the main model an open seat is 19.0 percentage points more likely to be contested than a seat for which a sitting member filed (*SE* = 2.0). The raw gap is similar: 29.2 percent of open seats were contested, against 12.9 percent of the rest. Clustering, the fixed effects and the unexpired-term indicator leave the estimate almost where it was in Column 1.

In Column 3 the difference grows to 35.2 points, and that figure needs care. Every seat with no candidate is an open seat, so leaving those seats out removes only open seats, all of them uncontested, and raises the rate of contests among the open seats that remain. Column 3 describes competition once somebody has filed. It does not show that an open seat can be counted on to draw a field.

The second expectation is also supported. In the main model a doubling of registered voters goes with a rise of about 5 percentage points in the probability of a contest (0.050, *SE* = 0.011), and the association holds in Column 3. In the raw data, 10.4 percent of seats were contested in districts with fewer than 500 registered voters and 36.5 percent in districts with 5,000 or more. Figure 1 plots the predictions of the main model. Between 100 and 10,000 registered voters, the predicted probability of a contest rises from 10.8 to 59.4 percent for an open seat and from 3.2 to 29.3 percent where a sitting member filed. The intervals are wide at the upper end, where there are few districts.

(picture: Line chart of the predicted probability of a contest, 100 to 10,000 registered voters. The solid line for open seats rises from 11 to 59 percent; the dashed line for seats with a sitting member rises from 3 to 29 percent. Shaded bands show 95 percent confidence intervals.)

Figure 1. Predicted probability of a contest by registered voters, open seats and seats with a sitting member

Note: Predictions from Table 2, Column 2 (N = 1,495), averaged over the seats as observed. Shaded bands are 95 percent confidence intervals from standard errors clustered by district (104 clusters), computed on the logit scale.

The third expectation is not supported. In the raw data, 27.4 percent of seats were contested when there was a district measure on the ballot and 17.1 percent when there was not. In the main model the difference is 5.0 points with a standard error of 3.6 (*p* = .165), and it is not statistically significant in any column. The 95 percent confidence interval runs from −2.0 to 12.0 points, so the data neither establish an association nor rule one out.

Races for an unexpired term look somewhat different in the raw data. They were contested more often than races for a full term (21.9 against 18.1 percent) and also went without a candidate more often (19.2 against 13.0 percent). They were more often open as well (42.5 against 32.7 percent), and in the main model the remaining difference in contestation is small and not significant (0.022, *SE* = 0.032).

Most differences among classes of district are small once size is taken into account. Library seats are the exception, 9.3 points more likely to be contested than rural fire seats in the main model (*p* = .025). The estimate is about the same size in Column 3 but falls short of significance there (*p* = .061), and with seven library districts we do not lean on it. No other class differs significantly from rural fire in any column.

#### Discussion and Conclusion

Voters in eastern Oregon’s special districts seldom have a choice of board member. Four seats in five are uncontested, and the share contested was little higher in 2025 than it had been in 2015. A form of government that taxes property and delivers essential services is for the most part filled without competition.

The uncontested seats are not all alike, however. A seat with one name on the ballot may mean that voters are content with the member they have, or that a challenger saw little chance of winning. Our evidence does not say which. A seat with no name means that nobody filed for the job. More than one seat in eight was of that kind, every one of them was open, and they were concentrated in small districts. Open seats are contested more often than others, but in a district with a few hundred voters the departure of a sitting member more often leaves a blank on the ballot than starts a race. Some boards cannot fill every seat from the names on the ballot and rely on write-in votes or an appointment.

This sets special districts apart from the offices on which research about uncontested seats has been built. In legislatures an uncontested seat is one that a party has declined to fight for. On these boards, where no party recruits and the office offers little, it may be one that nobody has asked for. Studies that count every uncontested seat alike will miss that difference. Nor is it the same everywhere, which fits Mullin’s (2009) view that the effects of specialized government depend on circumstances: candidates were scarce in water and sanitary districts and seldom lacking in health districts.

Several limits should be noted. The study covers eight counties in one region of one state, and its claims are about that region. The findings may not travel west of the Cascades, to urban special districts or to states where districts vote in November. The estimates are associations. Whether a seat is open, in particular, may itself depend on whether a member expects a challenge or can find a successor. The record also shows only how many names were printed on the ballot. We cannot describe the party registration or occupation of those who ran, and we do not know who was asked to run and declined, or how many sitting members stayed on because nobody else would. Those questions call for interviews with board members and district managers, which we hope to take up in later work.

#### References

Anzia, Sarah F. 2014. *Timing and Turnout: How Off-Cycle Elections Favor Organized Groups*. Chicago: University of Chicago Press.

Berry, Christopher R. 2009. *Imperfect Union: Representation and Taxation in Multilevel Governments*. New York: Cambridge University Press.

Burns, Nancy. 1994. *The Formation of American Local Governments: Private Values in Public Institutions*. New York: Oxford University Press.

Hajnal, Zoltan L., and Paul G. Lewis. 2003. “Municipal Institutions and Voter Turnout in Local Elections.” *Urban Affairs Review* 38 (5): 645–68.

Mullin, Megan. 2009. *Governing the Tap: Special District Governance and the New Local Politics of Water*. Cambridge, MA: MIT Press.

Oliver, J. Eric. 2012. *Local Elections and the Politics of Small-Scale Democracy*. With Shang E. Ha and Zachary Callen. Princeton, NJ: Princeton University Press.

Squire, Peverill. 2000. “Uncontested Seats in State Legislative Elections.” *Legislative Studies Quarterly* 25 (1): 131–46.

Trounstine, Jessica. 2011. “Evidence of a Local Incumbency Advantage.” *Legislative Studies Quarterly* 36 (2): 255–80.

U.S. Census Bureau. 2019. *2017 Census of Governments: Organization*. Washington, DC: U.S. Department of Commerce.

Wrighton, J. Mark, and Peverill Squire. 1997. “Uncontested Seats and Electoral Competition for the U.S. House of Representatives over Time.” *Journal of Politics* 59 (2): 452–68.
