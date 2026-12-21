# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## analysis\_code\_for\_checking.py

[Open the file](output/analysis_code_for_checking.py) · Python code, 5 KB

```
"""2024 Cow-Calf Operator Survey (WR-2024-03): models and prevalence for the manuscript.

Usage: python analysis_code_for_checking.py cowcalf_survey_locked.xlsx sample_dispositions.xlsx
Follows analysis plan v2, sections 3-6. Taylor linearization for a stratified design, no finite
population correction. Proportion CIs: logit scale, t on n - strata df. PR CIs: log scale, t on
n - strata - (coefficients - 1) df, the default in svyglm of the R survey package.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

survey, sample = sys.argv[1:3]

# Response rate (AAPOR RR3), unweighted, whole sample
c = pd.read_excel(sample, "sample", dtype={"disposition": str}).disposition.value_counts()
eligible = c[["1.1", "1.2", "2.1"]].sum()
unknown = c[["3.1", "3.2"]].sum()
e = eligible / (eligible + c[["4.1", "4.2", "4.3"]].sum())
print(f"RR3 = {c['1.1'] / (eligible + e * unknown):.4f}  (e = {e:.4f})")

# Analysis file: completes only (partials carry no weight)
d = pd.read_excel(survey, "respondents").merge(pd.read_excel(survey, "injuries"), on="op_id", how="left")
d = d[d.wt.notna()].reset_index(drop=True)
d["alone2"] = np.where(d.alone.isna(), np.nan, d.alone >= 4)
d["aggr2"] = d.aggr.replace(8, np.nan)                       # "not sure" = missing
d["days3"] = pd.cut(d.hand_days, [0, 9, 24, np.inf], labels=False)
d["herd3"] = pd.cut(d.cows, [0, 49, 99, np.inf], labels=False)
d["age3"] = pd.cut(d.age, [0, 44, 64, np.inf], labels=False)
d["male"] = np.where(d.sex.isna(), np.nan, d.sex == "M")
d["treated"] = d.care.isin([1, 2, 3]).astype(float)
wt, strata = d.wt.to_numpy(), d.stratum.to_numpy()
df_design = len(d) - len(np.unique(strata))


def design_var(u):
    """Variance of the column totals of u (n x k weighted influence values)."""
    total = 0
    for h in np.unique(strata):
        x = u[strata == h]
        x = x - x.mean(axis=0)
        total = total + len(x) / (len(x) - 1) * x.T @ x
    return total


def prevalence(y, domain, label):
    y, w = np.asarray(y, float), wt * domain
    p = (w * y).sum() / w.sum()
    se = np.sqrt(design_var((w * (y - p) / w.sum())[:, None])[0, 0])
    half = stats.t.ppf(0.975, df_design) * se / (p * (1 - p))
    lo, hi = (1 / (1 + np.exp(-(np.log(p / (1 - p)) + s * half))) for s in (-1, 1))
    print(f"  {label:34s}{int(y[domain].sum()):4d}/{domain.sum():<4d}{100*p:6.1f} ({100*lo:.1f}-{100*hi:.1f})")


def poisson(y, columns, use, w=wt):
    """Weighted log-link Poisson; returns coefficients and design-based covariance."""
    X = np.column_stack([np.ones(len(d))] + columns).astype(float) * use[:, None]
    y, w = np.asarray(y, float), w * use
    b = np.zeros(X.shape[1])
    b[0] = np.log((w * y).sum() / w.sum())
    for _ in range(100):
        mu = np.exp(X @ b)
        bread = np.linalg.inv((X * (w * mu)[:, None]).T @ X)
        step = bread @ X.T @ (w * (y - mu))
        b = b + step
        if np.abs(step).max() < 1e-12:
            break
    return b, design_var((X * (w * (y - np.exp(X @ b)))[:, None]) @ bread)


def show(label, fit, names):
    b, V = fit
    t = stats.t.ppf(0.975, df_design - len(b) + 1)
    for k, name in enumerate(names, 1):                      # exposures come first after the intercept
        s = t * np.sqrt(V[k, k])
        print(f"  {label:28s}{name:12s}{np.exp(b[k]):.2f} ({np.exp(b[k]-s):.2f}-{np.exp(b[k]+s):.2f})")


is_ = lambda v, level: (d[v] == level).to_numpy(float)
restraint = [is_("chute", 1), is_("chute", 3)]               # reference: manual
alone = [is_("alone2", 1)]
covariates = [is_("days3", 1), is_("days3", 2), is_("herd3", 1), is_("herd3", 2),
              is_("age3", 1), is_("age3", 2), is_("male", 1), is_("aggr2", 1)]
cc = d[["chute", "alone2", "days3", "herd3", "age3", "male", "aggr2"]].notna().all(axis=1).to_numpy()
injured, treated = d.injured.to_numpy(), d.treated.to_numpy()

for name, y in (("Cattle-related injury", injured), ("Medically treated injury", treated)):
    print(f"{name}: injured/total, weighted % (95% CI)")
    prevalence(y, np.ones(len(d), bool), "All")
    for lab, v, k in (("No chute or head gate", "chute", 1), ("Manual", "chute", 2), ("Hydraulic", "chute", 3),
                      ("Not usually alone", "alone2", 0), ("Usually alone", "alone2", 1)):
        prevalence(y, (d[v] == k).to_numpy(), lab)
print("Figure 1 groups")
for k, lab in ((1, "No chute"), (2, "Manual"), (3, "Hydraulic")):
    for a in (0, 1):
        prevalence(injured, ((d.chute == k) & (d.alone2 == a)).to_numpy(), f"{lab}, usually alone = {a}")

print(f"Prevalence ratios (95% CI); n = {cc.sum()}, left out = {(~cc).sum()}, "
      f"injured = {int(injured[cc].sum())}, treated = {int(treated[cc].sum())}")
three = ["no chute", "hydraulic", "alone"]
full = restraint + alone + covariates
show("Crude, restraint", poisson(injured, restraint, cc), three[:2])
show("Crude, working alone", poisson(injured, alone, cc), three[2:])
show("Adjusted", poisson(injured, full, cc), three)
show("Adjusted, treated injury", poisson(treated, full, cc), three)
show("Adjusted, unweighted", poisson(injured, full, cc, np.ones(len(d))), three)

b, V = poisson(injured, full + [restraint[0] * alone[0], restraint[1] * alone[0]], cc)
F = b[-2:] @ np.linalg.solve(V[-2:, -2:], b[-2:]) / 2
ddf = df_design - len(b) + 1
print(f"Interaction, joint Wald: F(2, {ddf}) = {F:.3f}, P = {stats.f.sf(F, 2, ddf):.3f}")
```

## cowcalf\_injury\_manuscript\_draft.docx

[Open the file](output/cowcalf_injury_manuscript_draft.docx) · Word document, 173 KB

**Running head:** Cattle-Related Injury in Cow-Calf Operators

**Authors:** Tuan Clark, MPH¹; John Li, MS²; Homer Grant, BS¹; Vernon Hernandez, DVM³; Delia Castro, PhD¹

¹White River Farm Health & Safety Institute, Springfield, Missouri

²Independent statistical consultant, Columbia, Missouri

³Hernandez Large Animal Veterinary Service, Bolivar, Missouri

**Corresponding author:** Tuan Clark, MPH, White River Farm Health & Safety Institute, 1840 W. Kearney Place, Suite 6, Springfield, MO 65803; tclark@whiteriverfarmhealth.org

**Article type:** Research Article

**Word counts:** abstract, 246; main text, 2,976

**Number of tables:** 3

**Number of figures:** 1

#### Abstract

**Objectives:** To estimate how many principal operators of cow-calf herds in southwest Missouri were injured by cattle in 2024, and whether injury was associated with the way cattle are restrained and with usually working cattle alone.

**Methods:** We surveyed a stratified random sample of 1,500 operations with 10 or more beef cows by mail, with phone follow-up. Injury meant being hurt by cattle, or while handling them, and getting professional care or losing 4 hours or more of normal activity. We estimated weighted prevalence and adjusted prevalence ratios (PRs) with 95% confidence intervals (CIs).

**Results:** There were 624 complete responses (response rate, 48.7%). In 2024, 120 operators were injured (weighted prevalence, 18.0%; 95% CI, 14.9%-21.5%). Compared with operators using manual equipment, injury was more common among those with no chute or head gate (adjusted PR, 1.71; 95% CI, 1.12-2.60). The hydraulic chute estimate was inconclusive (0.87; 0.51-1.49). For usually working alone, the adjusted PR was 1.44 (0.99-2.08) for any injury and 2.38 (1.39-4.07) for medically treated injury, a sensitivity analysis. About 18% of injuries happened while restraining or treating an animal in a chute, head gate, or alley.

**Conclusions:** Nearly 1 in 5 operators was injured in a year. Having no chute or head gate was associated with more injury. We did not find the expected lower prevalence with hydraulic chutes, but could not rule it out. Working alone may be associated with injury, more clearly with medically treated injury. A one-time survey cannot show cause.

**Keywords:** beef cattle; agricultural injury; livestock handling; working alone; cross-sectional survey; Missouri

#### Practical Applications

About 18 of every 100 cow-calf operators were hurt by cattle in 2024 badly enough to get medical care or lose at least 4 hours of normal activity. Injury was more common among operators with no chute or head gate than among those with a manual one. We could not tell whether hydraulic chutes are safer than manual ones. Operators who usually work alone may be hurt more often, and more of them had injuries that received medical care. About four in five injuries happened outside chute work, so sorting, loading, calving, and feeding deserve attention too.

#### Introduction

Missouri is one of the leading beef cow states.¹ In the southwest part of the state, cow-calf herds tend to be small, many operators also have an off-farm job, and much of the cattle work is done by one person with whatever facilities are on the place. Little of what is known about injuries from cattle comes from people like these.

One report covers deaths: 21 people killed by cattle in Iowa, Kansas, Missouri, and Nebraska from 2003 through 2008. About two-thirds were aged 60 years or older, and in about a third of cases the animal was known to have been aggressive before.² Workers’ compensation claims from Colorado show what hurts people on dairies and among cattle raisers and dealers,³ but claims come from hired workers, and most self-employed operators would never appear in them. The federal survey of workplace injury has been estimated to miss roughly three-quarters of nonfatal cases in crop and animal agriculture, and self-employed farmers are a large part of that gap.⁴ The direct way to learn about their injuries is to ask them.

Earlier studies that did ask farm people say little about cattle-handling facilities. A population-based study in five upper Midwest states counted animal-related injuries among all members of farm households, on all types of farm.⁵ A study of Iowa farmers with large livestock found that hearing aid use and doctor-diagnosed arthritis were associated with animal-related injury, but it looked at the farmer and not at the facilities.⁶ A meta-analysis of risk factors for farm injury of all kinds did not pool handling facilities.⁷ Good facility design and calm handling are recommended to protect people, on the basis of expert review.⁸

We surveyed principal operators of cow-calf herds in southwest Missouri to find out how many were injured by cattle in 2024, what they were doing, and how serious the injuries were. Our primary question was whether injury was associated with the way cattle are restrained: no chute or head gate, a manual one, or a hydraulic squeeze chute. Our secondary question was whether it was associated with usually working cattle alone. We expected injury to be more common without a chute, less common with a hydraulic chute, and more common among operators who usually work alone.

#### Methods

##### Design and Sample

This was a cross-sectional mail survey with phone follow-up. We report it according to the STROBE (Strengthening the Reporting of Observational Studies in Epidemiology) guideline.⁹ The frame was a commercial list of farm operators (Prairie States List Services, November 2024) with 9,794 operations listed as having 10 or more beef cows in 15 counties: Barry, Christian, Dade, Dallas, Douglas, Greene, Howell, Laclede, Lawrence, Newton, Ozark, Polk, Texas, Webster, and Wright.

In December 2024 we drew a stratified simple random sample of 1,500 operations without replacement: 600 of the 6,412 listed with 10 to 49 cows, 500 of the 2,318 with 50 to 99, and 400 of the 1,064 with 100 or more. Larger herds were oversampled so that hydraulic chutes would be seen in useful numbers. An operation was eligible if it had at least one beef cow at any time in 2024. The respondent was the principal operator, aged 18 years or older, meaning the person who makes most of the day-to-day decisions about the cattle.

With about 600 completed questionnaires we expected a 95% confidence interval (CI) on overall prevalence of about plus or minus 3.5 percentage points. We knew in advance that power to compare types of chute would be limited, hydraulic against manual in particular.

##### Data Collection

The questionnaire was piloted with 14 producers, and the question on restraint was reworded afterward so that the manual choice named a head gate. Mailings followed the Tailored Design Method.¹⁰ The first packet went out on January 13, 2025, with a cover letter, questionnaire, \$2 bill, and stamped return envelope. A reminder postcard went to the whole sample on January 27, and a second packet to those not yet heard from on February 18. From March 10 to 28, two interviewers made up to four phone attempts per number and completed the questionnaire by phone if the operator preferred. The field period closed on April 30, 2025. Data were entered twice; the 0.4% of fields that differed were settled against the paper form.

##### Outcome

Cattle-related injury was being hurt by cattle, or while handling cattle, in calendar year 2024 badly enough to get professional medical care or to be unable to do normal activities for 4 hours or more. The definition was adapted from the Regional Rural Injury Study, which also counted loss of consciousness.⁵ We counted operators injured at least once, not injuries. Those injured more than once described the injury that limited their activity longest. For a sensitivity analysis, medically treated injury meant that the injury described received care at a clinic (including urgent care or a chiropractor), an emergency department, or a hospital. All other operators were counted as not having one.

##### Exposures and Covariates

The primary exposure was what the operator mainly used to hold an animal for treatment: no chute or head gate (ropes, gates, or alley only), a manual head gate or manual squeeze chute (the reference group), or a hydraulic squeeze chute. The secondary exposure was how often the operator was the only person present when working cattle. “Usually” and “always” were compared with “never,” “seldom,” and “about half the time.”

Covariates were cattle-handling days in 2024 (1-9, 10-24, or 25 or more), reported herd size (under 50, 50-99, or 100 or more beef cows), age (under 45, 45-64, or 65 years or older), sex, and whether the operator kept any animal after it had charged or hurt someone. “Not sure” on the last item was treated as missing. Handling days and herd size were included because larger herds have both more exposure to cattle and better equipment, which could hide an advantage of hydraulic chutes in a crude comparison.

##### Statistical Analysis

We followed an analysis plan written before the sample was drawn (December 4, 2024). The data file was locked on November 14, 2025, before any outcome model was run. Within each list stratum, the weight was the estimated number of eligible operations divided by the number of completed questionnaires. Prevalence and percentages are weighted; counts are not. Standard errors allowed for the stratified design (Taylor linearization, no finite population correction). CIs for proportions used the logit scale.

We estimated prevalence ratios (PRs) with weighted Poisson regression, a log link, and design-based standard errors.¹¹ Odds ratios would overstate these ratios because the outcome is common.¹² One adjusted model held both exposures and all five covariates. Crude PRs came from one model for restraint and one for working alone, in the same respondents as the adjusted model. Operators missing any model variable were left out of the models, and nothing was imputed. Descriptive results use everyone with data on the items shown. We report PRs for the two exposures only, because the covariates are there to control confounding.¹³

To see whether the association with restraint differed by working alone, we added their two product terms and tested them jointly with a Wald test. In two planned sensitivity analyses we repeated the adjusted model for medically treated injury and repeated the main model without weights. Two unplanned descriptive comparisons are identified as such in the Results. Analyses were programmed in Python 3.13 with NumPy, SciPy, and pandas.

We report Response Rate 3 of the American Association for Public Opinion Research¹⁴: completed questionnaires divided by the sum of completes, partials, refusals, and the estimated number of eligible operations among those whose eligibility was never learned. We estimated that number from the share eligible among operations whose eligibility was settled.

#### Results

##### Response

Of 1,500 operations sampled, 624 completed the questionnaire (533 by mail, 91 at phone follow-up), 19 returned it with the injury section blank, and 62 with beef cows refused. Another 120 were not eligible: 96 had no beef cows in 2024, 12 had dissolved or lost their operator to death before 2024, and 12 were duplicates. Eligibility was unknown for 675: 626 from which nothing came back and 49 whose packets the post office returned. The 626 include 8 whose packets arrived too late to be entered. Among the 825 operations with settled eligibility, 85.5% were eligible. The response rate was 48.7%. Partial returns were not analyzed.

##### Operators and Operations

Most operators were men (83.8%), and 37.4% were aged 65 years or older (Table 1). Two-thirds (66.0%) had fewer than 50 cows, 38.4% had an off-farm job, and 44.0% usually or always worked cattle alone. By restraint, 128 operators had no chute or head gate, 358 used a manual one, and 128 used a hydraulic chute; 10 did not say. Operators without a chute or head gate tended to have smaller herds and fewer handling days. Those with hydraulic chutes tended to have larger herds and were more often men and younger than 45 years.

##### Injuries

In 2024, 120 of the 624 operators were injured, a weighted prevalence of 18.0% (95% CI, 14.9%-21.5%). Of these, 24 were injured more than once. Table 2 describes the injury that limited each operator longest. The most common activity was sorting, penning, or moving cattle through pens (35.2%). Restraining or treating an animal in a chute, head gate, or alley accounted for 17.9% (95% CI, 11.3%-27.2%). Kicks were the most common mechanism (32.2%), and the leg, knee, or foot was hurt most often (34.9%). A cow with a calf, or one calving, was involved in 32.9% of injuries and a bull in 11.1%. The operator was alone in 42.4%.

Just over half of injured operators (54.0%) got professional care, and 25.7% were seen in an emergency department or admitted to a hospital. The median time of limited activity was 3 full days (interquartile range, 2-10). For 39.6% it was a week or longer, and for 11.8% it was 30 days or longer.

##### Restraint and Injury

Injury was reported by 23.4% of operators with no chute or head gate, 16.2% of those with a manual one, and 16.1% of those with a hydraulic chute (Table 3). The models included 565 operators, 109 of them injured; 59 were left out because of missing answers.

Compared with operators using manual equipment, injury was more common among those with no chute or head gate. The crude PR was 1.49 (95% CI, 0.97-2.30) and the adjusted PR was 1.71 (95% CI, 1.12-2.60). For hydraulic chutes we did not see the expected lower prevalence. The crude PR was 1.01 (95% CI, 0.61-1.68) and the adjusted PR was 0.87 (95% CI, 0.51-1.49). That interval runs from about half the prevalence to about one and a half times.

##### Working Alone and Injury

Injury was reported by 21.2% of operators who usually worked cattle alone and 15.2% of the others. The crude PR was 1.34 (95% CI, 0.92-1.95) and the adjusted PR was 1.44 (95% CI, 0.99-2.08). The estimate is in the expected direction, but the interval runs from no difference to about double.

Within each type of restraint, prevalence was higher among those who usually worked alone, with wide, overlapping intervals (Figure 1). We saw no sign that the association with restraint depended on working alone (joint Wald test, F = 0.05 on 2 and 608 degrees of freedom; P = .95), but a survey this size could detect only a large difference of that kind.

##### Sensitivity Analyses

For medically treated injury (58 cases in the model), the adjusted PR was 1.86 (95% CI, 1.02-3.39) for no chute or head gate and 0.90 (95% CI, 0.41-1.99) for a hydraulic chute, close to the main results but less precise. For usually working alone it was 2.38 (95% CI, 1.39-4.07), larger than for injury overall. In an unplanned comparison, the difference by working alone was confined to injuries that received care: 14.3% of those usually working alone and 6.3% of the others had a treated injury, while 6.9% and 8.9% had an injury without professional care.

Without weights, the adjusted PRs were 1.56 (95% CI, 1.06-2.30) for no chute or head gate, 0.88 (95% CI, 0.55-1.41) for a hydraulic chute, and 1.34 (95% CI, 0.95-1.88) for usually working alone.

In a second unplanned comparison, the prevalence of injury was 17.7% (95% CI, 13.6%-22.7%) among operators who answered the first packet, 20.3% (95% CI, 14.9%-26.9%) among those who answered the second, and 14.0% (95% CI, 8.1%-23.0%) among those reached in the phone follow-up.

#### Discussion

Nearly 1 in 5 principal operators of cow-calf herds in southwest Missouri was injured by cattle, or while handling them, in 2024. One of our three expectations was borne out, one was not, and one remains open. Injury was more common among operators with no chute or head gate than among those with manual equipment. We did not find it less common among those with a hydraulic chute. It may be more common among those who usually work alone, and that association was stronger for medically treated injury.

The first finding is our firmest, but it is not certain. The estimate was similar for medically treated injury and without weights. The interval allows anything from a small difference (12% higher) to a large one (2.6 times), and the crude interval included no difference. What the finding means is less clear. Fewer than one in five injuries happened while an animal was being restrained or treated in a chute, head gate, or alley. Having no chute may mark other things we did not measure, such as weak pens and alleys or less help. Expert advice also looks to the whole facility and to how cattle are handled,⁸ but our data cannot separate these explanations.

The hydraulic chute result does not show that hydraulic and manual chutes are equally safe. Only 22 injured operators with hydraulic chutes were in the model. A worthwhile advantage, or a disadvantage, would fit our data. We adjusted for herd size and handling days, but not for the number of animals handled or the hours spent.

For working alone, the main estimate leaned toward more injury but did not exclude no difference. The stronger association with medically treated injury came from a sensitivity analysis, not the main test, and rests on 58 cases. An injury may turn out worse when no one is there to open a gate or turn an animal. Operators who work alone may be readier to get care, or the difference may be chance. Our exposure was the operator’s usual practice, not whether anyone was there when the injury happened.

Sorting and penning were among the leading activities in claims from Colorado cattle raisers and dealers,³ and sorting, penning, and moving cattle led here. Bulls were involved in 10 of the 21 deaths in the four-state report² but in about one in nine injuries in our survey, where cows, with or without calves, were involved in about two-thirds. Producers who watch only the bull may overlook the cows. Nearly half of injured operators got no professional care and would be missing from medical records. Our prevalence is not directly comparable with upper Midwest rates, which cover all household members and all types of farm.⁵

This study has limitations. First, it was cross-sectional. We asked about injuries in 2024 but about usual restraint and working alone in the present tense, in early 2025. An operator who was hurt and then bought a chute, or stopped working alone, could be counted under the new arrangement, which could hide real associations. Likewise, the aggressive animal kept in the herd may have been the one that hurt the respondent, and an injury may have cut handling days, so adjusting for these may not have worked as intended.

Second, just under half of eligible operations responded. A response rate at this level does not by itself mean large bias; what matters is whether responding was related to injury.¹⁵ If operators who had been hurt were more willing to answer, our prevalence is too high. Prevalence showed no steady trend from the first packet to the phone calls, but this is weak reassurance about those who never answered. The weights correct only for differences in response between herd-size strata.

Third, answers were self-reported and looked back as far as 15 months, so less serious injuries may have been forgotten. Fatal injuries were missed. Fourth, we left 59 operators (9.5%) out of the models because of missing answers. Fifth, one question on restraint says nothing about the condition of the equipment or how often it was used, and confounding by unmeasured differences is likely. Finally, the results apply to operations on a commercial list with 10 or more beef cows in 15 counties. Smaller or unlisted operations, hired hands, and family members were not covered.

With those cautions, the results suggest where extension and safety programs might look first. Operators with no chute or head gate are a reasonable group to reach, and a visit about restraint could take in pens, gates, and loading areas too. Lining up help for harder jobs is a sensible precaution for those who work alone, though our survey did not test it. Whether adding a chute, or changing to a hydraulic one, reduces injury needs a study that records equipment before injury occurs and includes enough hydraulic chutes to give a clear answer.

#### Conclusions

Nearly 1 in 5 principal operators of cow-calf herds in southwest Missouri was injured by cattle in 2024. Having no chute or head gate was associated with a higher prevalence of injury than having a manual one. We did not find the lower prevalence we expected with hydraulic chutes, and our data cannot settle whether there is one. Usually working alone may be associated with injury, and was more clearly associated with medically treated injury. Most injuries happened outside chute work, so prevention should cover the whole job of working cattle.

#### Declarations

**Ethics.** The Heartland Independent Review Board determined the study to be exempt as survey research (HIRB-24-1187, November 8, 2024). The cover letter explained the study. Returning the questionnaire, or completing it by phone, was taken as consent.

**Funding.** Missouri Farm Health Foundation, grant MFHF-2024-017. The foundation had no part in the design, analysis, writing, or decision to publish.

**Competing interests.** Vernon Hernandez was paid by Tri-Lakes Livestock Equipment, which sells manual and hydraulic squeeze chutes, for two producer talks in 2023. John Li was paid by the White River Farm Health & Safety Institute for statistical work on this study. Tuan Clark, Homer Grant, and Delia Castro have nothing to declare.

**Data availability.** De-identified data and the codebook are available from the corresponding author on request. County will be removed before the data are shared.

**Author contributions.** Tuan Clark: Formal analysis, Writing – original draft. John Li: Methodology, Data curation, Writing – review & editing. Homer Grant: Investigation, Project administration, Writing – review & editing. Vernon Hernandez: Conceptualization, Methodology, Writing – review & editing. Delia Castro: Conceptualization, Funding acquisition, Supervision, Writing – review & editing.

**Acknowledgments.** We thank Dylan Moreno and Billy Ward, who made the follow-up calls and entered the data, and Justin Banks, who organized the producer advisory group that tried out the questionnaire.

#### References

1\. US Department of Agriculture, National Agricultural Statistics Service. *2022 Census of Agriculture: United States Summary and State Data.* Vol 1, part 51. Report AC-22-A-51. USDA; 2024.

2\. Centers for Disease Control and Prevention. Fatalities caused by cattle—four states, 2003-2008. *MMWR Morb Mortal Wkly Rep.* 2009;58(29):800-804.

3\. Douphrate DI, Rosecrance JC, Stallones L, Reynolds SJ, Gilkey DP. Livestock-handling injuries in agriculture: an analysis of Colorado workers’ compensation data. *Am J Ind Med.* 2009;52(5):391-407.

4\. Leigh JP, Du J, McCurdy SA. An estimate of the U.S. government’s undercount of nonfatal occupational injuries and illnesses in agriculture. *Ann Epidemiol.* 2014;24(4):254-259.

5\. Erkal S, Gerberich SG, Ryan AD, Renier CM, Alexander BH. Animal-related injuries: a population-based study of a five-state region in the upper Midwest: Regional Rural Injury Study II. *J Safety Res.* 2008;39(4):351-363.

6\. Sprince NL, Park H, Zwerling C, et al. Risk factors for animal-related injury among Iowa large-livestock farmers: a case-control study nested in the Agricultural Health Study. *J Rural Health.* 2003;19(2):165-173.

7\. Jadhav R, Achutan C, Haynatzki G, Rajaram S, Rautiainen R. Risk factors for agricultural injury: a systematic review and meta-analysis. *J Agromedicine.* 2015;20(4):434-449.

8\. Grandin T. Safe handling of large animals. *Occup Med.* 1999;14(2):195-212.

9\. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *Lancet.* 2007;370(9596):1453-1457.

10\. Dillman DA, Smyth JD, Christian LM. *Internet, Phone, Mail, and Mixed-Mode Surveys: The Tailored Design Method.* 4th ed. Wiley; 2014.

11\. Zou G. A modified Poisson regression approach to prospective studies with binary data. *Am J Epidemiol.* 2004;159(7):702-706.

12\. Barros AJD, Hirakata VN. Alternatives for logistic regression in cross-sectional studies: an empirical comparison of models that directly estimate the prevalence ratio. *BMC Med Res Methodol.* 2003;3(1):21.

13\. Westreich D, Greenland S. The table 2 fallacy: presenting and interpreting confounder and modifier coefficients. *Am J Epidemiol.* 2013;177(4):292-298.

14\. American Association for Public Opinion Research. *Standard Definitions: Final Dispositions of Case Codes and Outcome Rates for Surveys.* 10th ed. AAPOR; 2023.

15\. Groves RM. Nonresponse rates and nonresponse bias in household surveys. *Public Opin Q.* 2006;70(5):646-675.

**Table 1.** Operators and Operations, Overall and by Main Way of Restraining Cattle, Southwest Missouri, 2024

[TABLE]

Characteristics of operators and operations by type of restraint

Values are unweighted number (weighted percentage). Percentages are of operators who answered the item, within each column.

^(a) Includes 10 operators who did not answer the question on restraint.

Missing answers among all 624 operators: age, 8; sex, 7; years working with cattle, 9; handling days, 13; stockers, 2; working alone, 7; bull, 2; aggressive animal, 16 (including 9 who answered “not sure”); off-farm job, 6; arthritis, 8; hearing, 8. “Usually works cattle alone” means usually or always the only person present when working cattle. “Known aggressive animal” means one kept in the herd after it had charged or hurt someone.

**Table 2.** The 120 Injuries Described: Circumstances, Nature, and Severity, Southwest Missouri, 2024

[TABLE]

Characteristics of the injuries described by 120 injured operators

Abbreviation: CI, confidence interval. One injury per injured operator: the one that limited normal activities longest. Numbers are unweighted. Percentages are of injured operators who answered the item.

^(a) Two answer choices were combined to protect participants.

Missing answers: activity, 2; mechanism, 1; animal involved, 3; alone at the time, 3; days of limited activity, 7.

**Table 3.** Prevalence of Cattle-Related Injury and Prevalence Ratios by Restraint and by Working Alone, Southwest Missouri, 2024

[TABLE]

Prevalence and prevalence ratios for injury

Abbreviations: CI, confidence interval; PR, prevalence ratio.

^(a) Planned sensitivity analysis. The injury described received care at a clinic, urgent care, chiropractor, emergency department, or hospital. All other operators were counted as not having a medically treated injury.

^(b) Numbers are unweighted. Includes everyone who answered the item: restraint was missing for 10 operators and working alone for 7.

^(c) All PRs are from the same 565 operators with no missing model variable (109 injured; 58 with medically treated injury); 59 were left out.

^(d) One weighted Poisson model per outcome, holding restraint and working alone together with cattle-handling days, reported herd size, age, sex, and keeping a known aggressive animal. Estimates for these covariates are not shown because they were included only to control confounding.

(picture: Dot plot of weighted injury prevalence with 95% confidence intervals for six groups: three types of restraint, each split by whether the operator usually works cattle alone. Prevalence is higher for those working alone in each pair, and the intervals overlap.)

**Figure 1.** Weighted prevalence of cattle-related injury in 2024 by main way of restraining cattle and by whether the operator usually works cattle alone. Symbols show prevalence and bars show 95% confidence intervals (CI). Labels give the weighted percentage and the unweighted number injured over the number of operators in the group. Operators missing either answer are not shown (n = 17).
