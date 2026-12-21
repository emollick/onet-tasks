# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BridgeBP\_one\_page\_for\_Nicole.docx

[Open the file](output/BridgeBP_one_page_for_Nicole.docx) · Word document, 39 KB

#### BridgeBP resubmission: what to agree, explain and settle before 9 June

To: Nicole Marshall. From: Lead Biostatistician, Biostatistics Core. Copy: Deepa Estrada. Ticket RSR-26-0417.

##### Your two questions

- **Readmission as primary: no.** BridgeBP sends patients in, so readmissions can rise because it works. With our hospitals the power is 18%. It stays as a secondary outcome, and the response tells Reviewer 1 why.

- **Aim 3: no.** The panel called it a separate project that would change BridgeBP mid-trial. It would also put us about \$280,000 over the ceiling. The data science group could propose it separately on existing records. Nothing in this trial depends on it.

##### What changed, and what people will ask you

- **Half the hospitals wait.** The stepped wedge is now a parallel trial with a baseline. Waiting hospitals start in July to September of 2029 (wave A) or 2030 (wave B). All are offered it before the award ends.

- **14 hospitals are now 11, in 10 units.** Patapsco Union and Severn Bend already run it. Middle Branch stops births in June 2027. Choptank Shore and Tred Avon share nurses, so they are drawn together.

- **The primary outcome is systolic pressure at six weeks, measured at home.** Patients enter on charted pressures, not diagnosis. Interpreter and smartphone exclusions are gone.

- **We withdraw the claim that the pilot lowered blood pressure.** Of the 6.5 mmHg fall, about 1.5 also happened at the other hospitals, and 2.9 was there before patients went home. What is left is only about 2. The trial is built to find 4, so a null result is a real possibility.

- **Aim 2 is now an estimate, not a test.** The trial could find a large difference in benefit between Black and other patients (4.2 mmHg or more). It cannot show that the benefit is equal. Please do not let anyone promise that it will.

- **We turned down the panel’s pair-matching.** With five pairs, the permutation test they prefer can never reach p \< 0.05.

- **There is no spare power.** It is 81% as planned, 59% if hospitals differ as much as our data allow, and 72% if we lose a unit.

##### To get or decide

| **What**                                                                                                                                                                         | **Who**     | **By**                              |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|-------------------------------------|
| Send Gary the letter wording below. Eleven hospitals sign, with Choptank Shore and Tred Avon agreeing to one draw.                                                               | You, Gary   | **Wed 27 May**; letters back 2 June |
| Get agreement that early hospitals pay their own running costs after their last follow-up births (July 2029 or July 2030). Only the waiting hospitals have agreed to pay so far. | Gary, Frank | 2 June                              |
| Confirm the starts: 3 hospitals in Jan-Mar 2028, up to 3 in Jan-Mar 2029, 3 in Jul-Sep 2029, up to 3 in Jul-Sep 2030.                                                            | Luz         | 2 June                              |
| Confirm wave B go-live (5 Feb 2028) and that patient lists can be built in June 2027 and May 2028.                                                                               | Tariq, Opal | 2 June                              |
| Confirm the examiners can do 104 visits a month and will stay with a patient at 160/110. Decide who is the on-call clinician for those calls.                                    | Opal; you   | 5 June                              |
| Check my permutation power run (script in the output folder). I reproduced James’s v3 exactly, then added the test we now propose.                                               | James       | 5 June                              |
| Approve the safety rule (Section 5), the age limit of 18, and the new title. Put my name on the forms as co-PI.                                                                  | You, Frank  | 5 June                              |

##### Does it fit? Yes, with \$20,798 to spare

| **Fixed lines F1-F10** | **6 hospital starts** | **2,225 BridgeBP patients** | **1,872 home visits** | **Direct**  | **12% indirect** | **Total**       |
|------------------------|-----------------------|-----------------------------|-----------------------|-------------|------------------|-----------------|
| \$1,627,000            | \$231,000             | \$345,804                   | \$366,912             | \$2,570,716 | \$308,486        | **\$2,879,202** |

This uses Frank’s rule for patients (half of 2,967 a year for 18 months) and assumes 15% get the cellular cuff. Cellular cuffs for everyone would go over the ceiling. If half of Middle Branch’s patients end up at BridgeBP hospitals, the total is about \$2,898,000.

##### Wording for the presidents’ letters

Wave A: Canton Basin, Loch Haven, Carroll Manor, Gwynn Oak, Elk Neck, Linthicum Women’s. Wave B: Choptank Shore with Tred Avon, Frederick Road, South Mountain, Piscataway Creek.

| \[Hospital\] will take part in BridgeBP. We accept the group and the start date that randomization gives us: \[wave A: January to March 2028 or July to September 2029\] \[wave B: January to March 2029 or July to September 2030\]. We will not start BridgeBP or any other remote postpartum blood pressure program before that date. If we are in the later group, we will pay for our own start-up, cuffs and nursing. If we are in the earlier group, we will pay our own running costs once our last follow-up patient is enrolled. We understand that every participating hospital will be offered BridgeBP before the award ends on 31 December 2030, unless the safety board advises against it. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

## BridgeBP\_permutation\_power\_check.py

[Open the file](output/BridgeBP_permutation_power_check.py) · Python code, 4 KB

```
"""BridgeBP resubmission: power of the primary analysis (Table 5 and Section 3.8).

10 units, two strata (wave A: 6 units, 3 to BridgeBP; wave B: 4 units, 2 to BridgeBP),
20 x 6 = 120 equally likely draws. Statistic: follow-up mean minus 0.45 x baseline mean,
BridgeBP minus waiting, within wave. Two-sided permutation p-value over all 120 draws.
Units order: Canton Basin, Loch Haven, Carroll Manor, Gwynn Oak, Elk Neck, Linthicum,
             Choptank+Tred Avon, Frederick Road, South Mountain, Piscataway Creek.
First block reproduces BridgeBP_design_power_v3.xlsx (PAR+B, K = 10, 60 then 120).
Needs numpy and scipy. Runs in a few minutes.
"""
from itertools import combinations
import numpy as np
from scipy import stats

BASE = np.full(10, 60.0)
FOLLOW = np.array([132, 132, 120, 132, 120, 132, 120, 132, 120, 132], float)
WAVE_A = np.array([1, 1, 1, 1, 1, 1, 0, 0, 0, 0], float)
DRAWS = []
for a in combinations(range(6), 3):
    for b in combinations(range(6, 10), 2):
        z = np.full(10, -1.0); z[list(a + b)] = 1.0
        DRAWS.append(z)
DRAWS = np.array(DRAWS)


def v3_power(delta, K, m1, m2, df, icc=0.021, cac=0.8, sd=12.9):
    """James's method: GLS on unit-period means, t reference."""
    s = sd**2
    v1, v2, c = s*(icc+(1-icc)/m1), s*(icc+(1-icc)/m2), s*icc*cac
    se = np.sqrt((v2 - c*c/v1)*4/K)
    t = stats.t.ppf(0.975, df)
    return 1 - stats.nct.cdf(t, df, delta/se) + stats.nct.cdf(-t, df, delta/se)


def simulate(delta=4.0, icc=0.021, cac=0.8, sd=12.9, base=BASE, follow=FOLLOW,
             n=200_000, weight=0.45, seed=417, lost=None):
    """lost = index of a unit that drops out after the draw (None = all 10 kept)."""
    rng = np.random.default_rng(seed)
    keep = np.array([i for i in range(10) if i != lost])
    k = len(keep)
    base, follow, draws = base[keep], follow[keep], DRAWS[:, keep]
    D = np.c_[WAVE_A[keep], 1 - WAVE_A[keep]]
    centre = np.eye(k) - D @ np.linalg.pinv(D)      # removes wave means
    s = sd**2
    v1, v2, c = s*(icc+(1-icc)/base), s*(icc+(1-icc)/follow), s*icc*cac
    hit_p = hit_t = 0
    for _ in range(4):
        q = n // 4
        e = rng.standard_normal((q, k, 2))
        x = np.sqrt(v1)*e[:, :, 0]
        y = c/np.sqrt(v1)*e[:, :, 0] + np.sqrt(v2 - c*c/v1)*e[:, :, 1]
        pick = rng.integers(len(draws), size=q)
        z = draws[pick]
        r = (y + delta*(z > 0) - weight*x) @ centre
        zc = draws @ centre
        size = (zc**2).sum(1)                        # 10 when all units are kept
        all_stats = np.abs(r @ zc.T) / np.sqrt(size)
        obs = all_stats[np.arange(q), pick]
        p = (all_stats >= obs[:, None] - 1e-9).mean(1)
        hit_p += (p <= 0.05 + 1e-9).sum()
        rss = (r**2).sum(1) - obs**2
        hit_t += (2*stats.t.sf(obs/np.sqrt(rss/(k-3)), k-3) <= 0.05).sum()
    var = (v2 - 2*weight*c + weight**2*v1).mean()
    half = stats.t.ppf(0.975, k-3)*np.sqrt(var*4/k)
    return f"permutation {hit_p/n:.3f}   t({k-3} df) {hit_t/n:.3f}   95% CI +/- {half:.2f}"


if __name__ == "__main__":
    print("v3 check, 60 then 120, K=10, 8 df (v3: 0.943 0.831 0.641):",
          [round(v3_power(4, 10, 60, 120, 8, i), 3) for i in (.008, .021, .052)])
    print("with one stratum, 7 df:", round(v3_power(4, 10, 60, 120, 7), 3))
    print("no effect (should be 0.05):", simulate(delta=0))
    for i in (.008, .021, .035, .052):
        print("ICC", i, simulate(icc=i))
    print("60 then 120 everywhere:", simulate(follow=np.full(10, 120.0)))
    print("completion 70%:", simulate(base=BASE*.7/.81, follow=FOLLOW*.7/.81))
    print("SD 14:", simulate(sd=14))
    print("CAC 0.6:", simulate(cac=0.6))
    print("wave B baseline halved:", simulate(base=np.where(WAVE_A == 1, 60.0, 30.0)))
    print("one unit lost (Elk Neck):", simulate(lost=4))
    for d in (3, 6.5):
        print("true effect", d, simulate(delta=d))
```

## BridgeBP\_resubmission\_narrative.docx

[Open the file](output/BridgeBP_resubmission_narrative.docx) · Word document, 208 KB

#### A. Response to Review

**BridgeBP: Remote Blood Pressure Follow-up After Hypertensive Pregnancy. A Cluster Randomized Trial in 11 Maryland Hospitals**

We thank the panel. The question has not changed, but the trial has. We now propose a parallel cluster randomized trial with a baseline period, in 11 hospitals that form 10 units. Its one primary outcome is systolic pressure six weeks after birth, measured at home by examiners who are not told the hospital or its group.

**PC1. Statistical approach.** We have dropped the stepped wedge. Follow-up starts only after BridgeBP has had a full quarter to settle, so an effect that grows over the first months cannot distort the result. Correlation now decays over time. The September value of 0.01 had no source. We now use 0.021 from our own 2024 and 2025 visits, and show power across its confidence interval. The primary test is a permutation test. To limit chance imbalance we randomize within two strata and adjust for each hospital’s baseline and patient mix. **We decline pair-matching.** Our 10 units would make five pairs and only 32 possible draws, so a two-sided permutation test could never give a p-value below 0.0625. We could not have both, and we kept the test.

**PC2. The pilot.** The pilot does not show that BridgeBP lowers blood pressure, and we withdraw that claim. More severe hypertension was found because more patients had a reading: among those with one, 13.4% were severe before and 14.3% after. Clinicians also began to diagnose milder cases, which lowers average pressure. Readmissions rose from 18 to 30. The pilot cannot say whether that was harm or needed care. The trial enrolls on charted blood pressure, not diagnosis, and measures both groups the same way.

**PC3. Aim 3.** Removed. BridgeBP will not change during the trial.

**PC4. Inequities.** Patients who need an interpreter or have no smartphone are now included. Reviewer 3 advised us to power Aim 2 or remove it. **We decline both.** The 2026 guidelines require an aim on inequities, and 10 units cannot reliably detect a difference in effect between Black and other patients smaller than 4.2 mmHg. Aim 2 therefore estimates that difference, states its precision, and will not read an unclear result as equality.

**PC5. Feasibility.** Section 6 gives a schedule by quarter. No more than three hospitals start in any quarter, which is our nursing team’s limit. Every baseline, start and follow-up falls outside the freeze around each hospital’s move to the new electronic record.

**Other advice we decline.** Readmission as the primary outcome (Reviewer 1): BridgeBP sends patients in when pressure stays high, so more readmissions could mean better care or worse. Power to detect a fall from 2.9% to 2.0% is 18%. We report it as a secondary outcome. Randomizing patients (Reviewer 3): a ward cannot teach only half its patients. When one hospital tried, everyone got the teaching. Missing readings (Reviewer 2): the reviewer expected that counting missing readings as normal would matter little. It matters a great deal, because 46% had a reading before BridgeBP and 85% after. We no longer use that outcome to judge BridgeBP.

**Other changes.** Fourteen hospitals have become 11. Two already run BridgeBP and will not stop, and one closes its maternity unit in June 2027. Two of the 11 share one postpartum staff and are randomized together, which makes 10 units. Patients now enter on charted blood pressure rather than diagnosis.

#### B. Specific Aims

More than half of pregnancy-related deaths in the United States happen after the day of birth, and hypertensive disorders of pregnancy are among the leading causes \[1,2\]. Blood pressure usually peaks three to six days after birth, when most patients are already at home. Guidelines call for a blood pressure check within 72 hours for severe hypertension and within 7 to 10 days for everyone else \[3,4\]. In 2025, at the 12 Patapsco Union Health System (PUHS) birth hospitals without a remote program, only 51% of diagnosed patients had any reading within 10 days.

BridgeBP sends patients home with a cuff that transmits their readings. They measure twice a day for 10 days, and a nurse acts the same day on any reading that is high. It reaches far more patients than office visits do. Nobody knows whether it leaves them with lower blood pressure. Our own pilot could not tell us, because the patients being counted changed when the program began. Health systems must now decide whether to pay for programs like this one without that answer.

We will randomize 11 PUHS hospitals, in 10 units, to start BridgeBP either during the trial or once their part of it ends. Every unit gives six months of baseline data and 12 months of follow-up. Patients enter on blood pressures charted before discharge, whatever their diagnosis, language or phone.

**Aim 1. Determine whether BridgeBP lowers blood pressure six weeks after birth.** The primary outcome is mean systolic pressure 39 to 49 days after birth. An examiner who is not told the hospital or its group measures it in the patient’s home. The trial has 81% power to detect a difference of 4 mmHg. Cardiologists, obstetric leaders and patient advisors agreed that this is the smallest difference that would change what they do.

**Aim 2. Measure how far BridgeBP works, and whom it reaches, among Black patients compared with all other patients.** Within each hospital we will estimate (a) the difference in BridgeBP’s effect on six-week systolic pressure, to within about 2.9 mmHg either way, and (b) the difference in its effect on having any blood pressure checked within 10 days of discharge, to within about 7 percentage points either way. These are estimates, not tests of a hypothesis. The trial can find a large difference in effect between groups. It cannot rule out a small one, and we will say so.

Secondary outcomes are emergency visits and readmissions for hypertension, severe maternal morbidity or death, and the share of patients still hypertensive at six weeks. They will show what BridgeBP does to the use of care, and whether it is safe.

**What will be known at the end.** On 31 December 2030 the field will have a randomized answer, from ordinary hospitals of every size, to whether remote follow-up in the first 10 days leaves patients with lower blood pressure a month after it stops. If the answer is yes, health systems will have a tested program that also serves patients who have no smartphone or need an interpreter. If it is no, they will know that better follow-up alone is not enough, and can put their nurses’ time elsewhere. Either way, every participating hospital will have been offered BridgeBP before the award ends.

#### C. Research Plan

##### 1. Significance

Hypertensive disorders of pregnancy complicated 13% of delivery hospitalizations in the United States in 2017 and 16% in 2019 \[1\]. Pregnancy-related death is about three times as common among Black women as among White women \[2\]. The first days at home are a dangerous time, because pressure is still rising and often nobody is measuring it.

The usual answer is an office visit within 10 days. It fails for ordinary reasons: a newborn, no transport, no paid leave, no child care. Remote monitoring solves the problem of being seen. In a randomized trial of 206 patients at one Philadelphia hospital, it raised the share with a blood pressure recorded within 10 days from 44% to 92% \[5\]. A nonrandomized comparison also favored it \[6\]. These studies show that care was delivered. To our knowledge, no trial has shown whether patients have lower blood pressure afterwards, across hospitals that differ in size and staffing.

That question is urgent because usual care is moving. At the 12 PUHS hospitals without BridgeBP, the share of diagnosed patients checked within 10 days rose from 39% in 2024 to 51% in 2025. A before-and-after study cannot separate that improvement from the effect of a program, and we do not assume that the comparison group will stand still. Hospitals need to know whether a nurse-run program does better than the usual care of 2028 to 2030. That is the comparison this trial makes.

BridgeBP lasts 10 days, but hypertension often does not, and these patients carry a higher lifetime risk of cardiovascular disease. We measure the primary outcome a month after monitoring ends for that reason. It asks whether early treatment leaves a lasting benefit. Patients keep the cuff.

##### 2. Preliminary work: what the pilot shows and what it cannot show

BridgeBP started at Patapsco Union Medical Center and Severn Bend Medical Center on 6 January 2025 and is now standard care at both. Table 1 compares calendar 2024 with calendar 2025. Our first application used data only through June 2025. Births, vital signs, diagnoses and clinic visits come from the PUHS record. Emergency visits and readmissions at any Maryland hospital come from the state health information exchange.

Table 1. Pilot at two hospitals, before and after BridgeBP

| **Measure**                                                       | **2024, before**   | **2025, after**    |
|-------------------------------------------------------------------|--------------------|--------------------|
| Births                                                            | 5,395              | 5,315              |
| Two or more charted readings of 140/90 or higher (per 100 births) | 827 (15.3 per 100) | 802 (15.1 per 100) |
| Hypertensive disorder diagnosed at discharge (per 100 births)\*   | 667 (12.4 per 100) | 880 (16.6 per 100) |
| Any blood pressure recorded within 10 days of discharge           | 306 (45.9%)        | 747 (84.9%)        |
| Reading of 160/110 or higher recorded within 10 days              | 41 (6.1%)          | 107 (12.2%)        |
| The same, as a share of patients who had any reading              | 41 of 306 (13.4%)  | 107 of 747 (14.3%) |
| Emergency or triage visit for hypertension, 42 days               | 47 (7.0%)          | 69 (7.8%)          |
| Readmission for hypertension, 42 days                             | 18 (2.7%)          | 30 (3.4%)          |
| Mean systolic pressure, last reading before discharge             | 139.2 mmHg         | 136.3 mmHg         |
| Attended the routine 6-week visit                                 | 381 (57.1%)        | 606 (68.9%)        |
| Mean systolic pressure at that visit, attenders only              | 131.8 mmHg         | 125.3 mmHg         |

\*Denominator for every row below it, unless the row says otherwise.

**What it shows.** The program can be delivered. Enrollment was 41% of diagnosed patients in the first month, reached 80% in the fourth, and stayed at about that level or above. The share of patients with a reading nearly doubled.

**Why severe hypertension seemed to double.** More patients were measured. Among patients with a reading, the severe share barely moved (Figure 1B). A patient with no reading had been counted as not severe, which hid severe pressure before BridgeBP and revealed it afterwards.

(picture: Two line charts by quarter, 2024 to 2025. A: patients with two high readings per 100 births stay near 15 while diagnoses rise from 12 to 17 after BridgeBP starts. B: severe readings stay near 14 percent of patients with a reading but rise from 6 to 13 percent of all diagnosed patients.)

Figure 1. Pilot hospitals by quarter, 2024 and 2025. Source as Table 1.

**Why lower pressure at six weeks is not evidence of benefit.** Mean systolic pressure at the 6-week visit fell by 6.5 mmHg. At least three things other than BridgeBP contributed. First, the patients changed. Clinicians began to enter the diagnosis so that patients with borderline pressure could go home with a cuff. Diagnoses rose by a third while charted high readings stayed flat (Figure 1A). Mean pressure was already 2.9 mmHg lower before anyone left the hospital. Second, pressure also fell by about 1.5 mmHg at the 12 hospitals without BridgeBP. Third, more patients came to the visit. What remains once these are removed is uncertain, and it may be small.

**Readmissions and emergency visits.** Reviewer 1 asked whether BridgeBP makes patients anxious or brings in people who need not come. Readmissions rose from 18 to 30, or from 3.3 to 5.6 per 1,000 births. The protocol sends in patients whose pressure stays at 160/110, and some of them would once have been at home and unaware. That is a reason to expect more readmissions, but not proof that each was needed. The numbers are small and there was no comparison group. Only a trial can settle it. If BridgeBP raised pressure through worry, the primary outcome would show it.

The pilot shaped the trial in three ways. Patients enter on charted vital signs, which BridgeBP did not change. The outcome is measured in the same way in both groups. The trial is sized on the smallest difference that matters, not on the pilot’s 6.5 mmHg.

##### 3. Design and methods

###### 3.1 Design, and why hospitals are randomized

This is a parallel cluster randomized trial with a baseline period and fresh patients in each period \[7\]. Each unit contributes six months of baseline births. Half the units then start BridgeBP. After a quarter to start and a quarter to settle, every unit contributes 12 months of follow-up births. The remaining units start BridgeBP when their follow-up ends.

**Why not randomize patients?** A trial of 400 patients would be cheaper, and large enough if the groups could be kept apart. They cannot. BridgeBP changes how the whole ward teaches, posts blood pressure limits and reviews its weekly results. Severn Bend tried to give it to only some of its patients for two weeks in December 2024, and everyone received the teaching. Telephone programs run from outside the ward do not have this problem.

**Why not keep the stepped wedge?** BridgeBP takes about a quarter to reach full use. When an effect grows after the start, the usual stepped-wedge analysis can be badly wrong \[8\]. With 10 units and 1,800 home visits, a stepped wedge has 91% power if the effect is assumed to be immediate, but 67% if it is allowed to grow. A parallel trial with the same visits has 75% power without a baseline and 83% with one, before the small cost of stratifying.

###### 3.2 Hospitals and units

Table 2 lists all 14 PUHS birth hospitals. Three cannot be randomized. Patapsco Union and Severn Bend already run BridgeBP as standard care and will not switch it off. Middle Branch will close labor and delivery, with its last births on 30 June 2027, the day before baseline begins. Most of its families are expected at Canton Basin and some at Loch Haven, both in wave A, so the change is in place before either is measured. Choptank Shore and Tred Avon share one postpartum manager, one schedule and the same nurses, so they are one unit. That leaves **11 hospitals in 10 units**.

Table 2. PUHS birth hospitals, calendar 2025

| **Unit**       | **Hospital**                                           | **Record wave** | **Births** | **Qualifying patients** | **Black, %** | **Interpreter needed, %** | **No smartphone or data plan, %** |
|----------------|--------------------------------------------------------|-----------------|------------|-------------------------|--------------|---------------------------|-----------------------------------|
| 1              | Canton Basin                                           | A               | 2,640      | 425                     | 58           | 17                        | 14                                |
| 2              | Loch Haven                                             | A               | 2,310      | 365                     | 64           | 9                         | 15                                |
| 3              | Carroll Manor                                          | A               | 1,180      | 179                     | 9            | 4                         | 7                                 |
| 4              | Gwynn Oak                                              | A               | 1,940      | 310                     | 67           | 8                         | 13                                |
| 5              | Elk Neck                                               | A               | 1,070      | 163                     | 12           | 4                         | 11                                |
| 6              | Linthicum Women’s                                      | A               | 2,720      | 416                     | 35           | 13                        | 8                                 |
| 7              | Choptank Shore + Tred Avon                             | B               | 1,300      | 202                     | 28           | 11                        | 14                                |
| 8              | Frederick Road                                         | B               | 2,050      | 308                     | 28           | 15                        | 6                                 |
| 9              | South Mountain                                         | B               | 1,260      | 197                     | 11           | 5                         | 10                                |
| 10             | Piscataway Creek                                       | B               | 2,480      | 402                     | 69           | 24                        | 12                                |
|                | **Randomized total**                                   |                 | **18,950** | **2,967**               | **44**       | **12**                    | **11**                            |
| Not randomized | Patapsco Union; Severn Bend (BridgeBP already running) | A; B            | 5,315      | 802                     | 45           | 13                        | 11                                |
| Not randomized | Middle Branch (maternity unit closes June 2027)        | A               | 870        | 143                     | 71           | 11                        | 18                                |

Qualifying patients are defined in Section 3.4. Percentages are of births. Source: PUHS analytics, run 4 May 2026. Wave is the hospital’s go-live group for the new record.

###### 3.3 Randomization

Units are randomized within electronic-record wave: three of six in wave A and two of four in wave B. Waves run a year apart, so each BridgeBP unit is compared only with units in the same calendar period and on the same record system. There are 20 x 6 = 120 equally likely draws. A Core statistician with no other role in the trial makes one draw for both waves and keeps it sealed. Each wave learns its result two weeks before its starting quarter, when baseline births are nearly complete.

We considered keeping only the 80 best-balanced draws \[9\]. That would cap the gap between groups in the share of births to Black patients at 20 points, instead of 38. It would also cost the permutation test about 2.5 points of power and take the trial below 80%. We keep all 120 draws and deal with imbalance in the analysis (Section 3.7).

###### 3.4 Participants

A patient qualifies with two or more charted readings of 140 systolic or 90 diastolic or higher, at least 4 hours apart, between 20 weeks of pregnancy and discharge from the birth admission. A nightly query of vital signs finds these patients in the same way at every hospital. Vital signs schedules are the same at all of them. A diagnosis is not needed. This matters, because clinicians diagnose more freely once they have a cuff to offer, and a trial that enrolled on diagnosis would compare different patients.

Patients must be 18 or older, because the home visit needs their own consent. Language, phone and insurance do not affect entry. Patients who live outside Maryland, 1% to 2% of births, receive whatever care their hospital is assigned but are not in the outcome analysis, because neither our examiners nor the state exchange can reach them.

###### 3.5 BridgeBP and usual care

**BridgeBP.** Before discharge the nurse fits the cuff and watches the patient send one reading. The patient measures twice a day for 10 days. A BridgeBP nurse calls the same day for any reading of 150/100 or higher and starts or adjusts medication under protocol. A reading of 160/110 or higher that persists after 15 minutes leads to same-day evaluation in an emergency department or obstetric triage. The ward uses a standard order set and teaching plan and gets a weekly report. Patients with a smartphone receive a Bluetooth cuff and text prompts in English, Spanish, Haitian Creole, Amharic, French or Nepali. Patients without one receive a cellular cuff that needs no phone, and nurses call instead of texting, through an interpreter when needed. The readings and the nurse response are the same. We have been using 40 cellular cuffs this way since February 2026.

**Tracking delivery.** Every month we will report, for each BridgeBP hospital, the share of qualifying patients who go home with a cuff, the share who send a reading, and the share of high readings answered the same day. If enrollment is below 80% at the end of the settling quarter, the nursing team returns to the ward. Follow-up starts on time regardless, so the result reflects what hospitals actually achieve.

**Usual care** is discharge teaching and an appointment for a blood pressure check within 10 days. It will be free to improve, and we will report how it does. Waiting hospitals agree not to start any remote blood pressure program before their assigned date.

###### 3.6 Outcomes

The primary outcome is mean systolic pressure 39 to 49 days after birth. A contract examiner visits the home and takes three seated readings on the examiner’s own calibrated monitor. The mean of the last two counts. Examiners work from a list of names, addresses and visit windows that does not show hospital or group. The same contractor completed 79% and 83% of visits in the two arms of our LIPID-Home study.

We considered three alternatives. Severe pressure found in the record depends on who is checked, which is what BridgeBP changes. Blood pressure at the routine clinic visit misses 48% of Black patients and 31% of others, who do not attend. Readmission can move in either direction when care improves, and is too rare to test here.

Table 3. Outcomes

| **Outcome**                                                                 | **Source**                                     | **Who has a value**                                           | **Role**                                                |
|-----------------------------------------------------------------------------|------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------|
| **Mean systolic pressure, days 39 to 49**                                   | Home examiner                                  | Random sample of qualifying patients; 81% completion expected | **Primary** (Aims 1, 2a)                                |
| Mean diastolic pressure; share at 140/90 or higher                          | Same visit                                     | Same                                                          | Secondary                                               |
| Any blood pressure recorded within 10 days of discharge                     | PUHS record and BridgeBP feed                  | All qualifying patients                                       | Secondary: reach, not health (Aim 2b)                   |
| Emergency or triage visit, and readmission, for hypertension within 42 days | State exchange                                 | All who live in Maryland                                      | Secondary and safety                                    |
| Severe maternal morbidity or death within 42 days                           | State exchange, birth admission, vital records | All who live in Maryland                                      | Safety: 0.8% in usual care, so described and not tested |

###### 3.7 What we estimate and how we test it

**Estimand \[10,11\].** We estimate the difference in mean six-week systolic pressure if all these units, rather than none, used BridgeBP in its settled form. It covers all qualifying patients, enrolled in BridgeBP or not and on medication or not, because both are part of how the program works. Each unit counts equally.

**Sampling.** Each month a random sample from each unit’s list goes to the examiners. The target is 60 completed baseline visits per unit. In follow-up it is 120 at the four smallest units and 132 at the other six. The total is 1,872.

**Primary analysis.** First, a regression that ignores group adjusts each patient’s pressure for facts fixed before BridgeBP could act: age, parity, race and ethnicity, chronic hypertension, weeks of pregnancy and days since birth. Last pressure before discharge is left out because the program could change it. Second, for each unit we take the mean in follow-up minus 0.45 times the mean at baseline. The weight is fixed in advance, because 10 units are too few to estimate it well. Third, we compare BridgeBP and waiting units within each wave and combine the waves. Finally, we repeat the calculation for all 120 draws that could have happened. The p-value is the share of draws with a difference at least as large as the one observed. It is exact for any number of units, and the smallest possible value is 2/120, or 0.017. Inverting the test gives the 95% confidence interval.

**Checks.** A mixed model with effects for unit and for unit by period and a Kenward-Roger correction \[12\] should agree with the primary analysis. For the 19% of visits we expect to miss, we will reweight completed visits to resemble everyone sampled, then report how different the missed patients would have to be to change the conclusion. There is one primary test. Binary outcomes are compared as differences in unit percentages by the same permutation method. Other outcomes are reported with confidence intervals and no claim of significance.

**Aim 2.** The same method is applied to the difference between Black and other patients within each unit \[13\]. We also report BridgeBP’s effect in each group separately. Section 4 gives the precision.

Table 4. Could the answer be wrong for a reason other than BridgeBP?

| **What could mislead us**              | **What we do about it**                                                                                                                                         |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Care is improving everywhere           | Both groups are followed over the same months and compared within a wave                                                                                        |
| The new record changes what is charted | Baseline and follow-up both come after the move. The primary outcome does not use charted pressures                                                             |
| BridgeBP changes who is diagnosed      | Patients enter on vital signs. We report qualifying patients per 100 births by group to confirm that entry stays equal                                          |
| BridgeBP changes who gets measured     | Examiners visit a random sample from both groups on the same schedule                                                                                           |
| The measurer knows the group           | Examiners are not told hospital or group and use their own calibrated monitors. A patient may mention it, but the examiner does not choose which readings count |
| More missed visits in one group        | Completion is tracked by group by staff outside the trial team, then examined in the missing-data analyses                                                      |
| A lopsided draw with few hospitals     | Randomization within wave, adjustment for baseline and patient mix, and a test that is exact for 10 units                                                       |
| BridgeBP spreads to waiting hospitals  | Whole hospitals are randomized, two that share staff count as one, and waiting hospitals agree not to start early                                               |

###### 3.8 Power

**Why 4 mmHg.** On 12 March 2026 a group of two cardiologists, three obstetric leaders, two patient advisors and the contact PI agreed that 4 mmHg is the smallest difference in six-week systolic pressure that would change what they do. The pilot’s 6.5 mmHg would give 99% power, but Section 2 explains why we do not plan on it.

**Planning values.** From routine 6-week visits at the 12 hospitals without BridgeBP in 2024 and 2025: standard deviation 12.9 mmHg, intracluster correlation (ICC) 0.021 (95% CI 0.008 to 0.052), and 80% of that correlation kept from one period to the next \[14\]. The mean of two calibrated readings should vary less than one clinic reading. We do not count on that, or on any gain from adjusting for patient mix.

Table 5. Power with 10 units and 1,872 home visits, two-sided 5%

| **Intracluster correlation**                  | **0.008 (lower limit)** | **0.021 (planned)** | **0.035** | **0.052 (upper limit)** |
|-----------------------------------------------|-------------------------|---------------------|-----------|-------------------------|
| **Power for 4 mmHg, permutation test**        | 91%                     | **81%**             | 70%       | 59%                     |
| Power for 4 mmHg, t-test on unit means (7 df) | 93%                     | 82%                 | 71%       | 61%                     |
| Smallest difference detectable with 80% power | 3.3 mmHg                | 4.0 mmHg            | 4.6 mmHg  | 5.2 mmHg                |
| Expected 95% confidence interval, either way  | 2.4 mmHg                | 2.8 mmHg            | 3.2 mmHg  | 3.7 mmHg                |

Permutation power is from 200,000 simulated trials per cell, each tested against all 120 draws.

**If other assumptions are off,** one at a time with the ICC at 0.021, power is 78% if visit completion is 70%, 74% if the standard deviation is 14, 74% if the correlation kept between periods is 60%, and 57% if the true effect is 3 mmHg. If a unit were lost altogether, power would be 72%. We have no spare hospitals, and more visits per hospital would add little if the ICC is high. Our protection is that outcomes do not depend on a hospital’s cooperation. If a hospital stops BridgeBP, its patients are still visited, followed through the state exchange and analyzed in their assigned group.

If the trial finds no clear effect, the interval will show what can be ruled out. An observed difference of 1 mmHg or less, for example, would be expected to exclude a benefit of 4 mmHg.

##### 4. Inequities

**Who was left out.** Under our first application’s rules, about one patient in five would have been excluded for language or lack of a smartphone. At the 11 hospitals, 12% of births need an interpreter, 11% have no smartphone or data plan, and about 2% have both. At Piscataway Creek 24% need an interpreter. Enrolling on diagnosis would have missed more. In 2025, the 12 hospitals without BridgeBP had 3,110 patients with qualifying pressures but 2,533 diagnoses. None of these exclusions remains.

**What Aim 2 asks.** Black patients are 44% of births at the trial hospitals. In 2025, at the 12 hospitals without BridgeBP, 52% of diagnosed Black patients attended the 6-week visit, compared with 69% of other patients. A program that comes to the patient could narrow that gap in follow-up. It could also do nothing for blood pressure, or help those already best served. Aim 2 asks which, with the following precision.

- **Effect on blood pressure.** The difference in BridgeBP’s effect between Black and other patients will be known to within about 2.9 mmHg either way. The smallest difference we could reliably detect is 4.2 mmHg, as large as the whole effect the trial is built to find. This assumes that the gap between the groups does not itself vary between hospitals. If it does, the estimate will be less precise.

- **Effect within each group.** We will estimate the effect among Black patients to within about 3.6 mmHg either way, and among other patients to within about 3.3.

- **Effect on reach.** All qualifying patients count toward the 10-day check, so the change in the gap between Black and other patients will be known to within about 7 percentage points either way. This assumes 51% are checked in usual care and 80% with BridgeBP, and again that the gap is similar across hospitals. The gap in clinic attendance is now 17 points, so a program that closed most of a gap that size would be clearly seen.

We will report the estimates and intervals whatever they show. An interval that includes zero will be described as unclear, not as equal benefit. Patients who need an interpreter are 13% of births, and the smallest detectable difference for them is 6.1 mmHg. We will therefore describe results by language and by phone access without testing them. We will also report who was sampled but not reached at home, by race, language and hospital.

**Who shapes the work.** Our advisory board has eight patient members, five of them Black. It will review the visit script, the translated texts and the plain-language results. Two patient advisors helped set the 4 mmHg target. Community partner organizations will help us reach patients and report back to them. Race is used here as a marker of unequal treatment, not of biology.

##### 5. Human participants

**Consent.** The PUHS Institutional Review Board will oversee the trial. We will ask it to waive consent for hospital assignment and for outcomes taken from records. BridgeBP extends recommended care, the added risk is minimal, and a ward-wide program cannot be given or withheld patient by patient \[15\]. Each hospital president gives permission in writing. Any patient may refuse BridgeBP. The home visit is research, so consent is required. A central call team that is not told the group will obtain it when booking, in the patient’s language. We will also ask permission to contact patients about later studies of heart health.

**Risks and monitoring.** The risks are overtreatment, unneeded emergency visits, worry, and loss of privacy. A safety monitoring board of three members, with a medical monitor, meets twice a year. It sees readmissions, emergency visits, severe morbidity and deaths by group, and can recommend changes or stopping for harm. There is no early look at benefit, because so few units could not support one.

**If the trial finds a dangerous pressure.** The rule is the same in both groups. If a home visit reading is 160/110 or higher, the examiner repeats it after 15 minutes. If it persists, the examiner stays and calls the on-call study clinician, who arranges same-day evaluation. Chest pain, trouble breathing, severe headache, changes in vision, confusion or weakness means an immediate call to 911. Patients with readings of 140/90 or higher get the result in writing, and their clinician gets it within two working days. The outcome is recorded before any of this, so the safety rule cannot affect it.

##### 6. Timeline and feasibility

Table 6. Schedule by quarter

|                                | **2027** |        |        |        | **2028** |        |        |        | **2029** |        |        |        | **2030** |        |        |        |
|--------------------------------|----------|--------|--------|--------|----------|--------|--------|--------|----------|--------|--------|--------|----------|--------|--------|--------|
| **Calendar quarter**           | **Q1**   | **Q2** | **Q3** | **Q4** | **Q1**   | **Q2** | **Q3** | **Q4** | **Q1**   | **Q2** | **Q3** | **Q4** | **Q1**   | **Q2** | **Q3** | **Q4** |
| Approvals, contracts, training | X        | X      |        |        |          |        |        |        |          |        |        |        |          |        |        |        |
| Wave A (6 units, 6 hospitals)  | Z        | Z      | B      | B      | S        | R      | F      | F      | F        | F      |        |        |          |        |        |        |
| Waiting hospitals start        |          |        |        |        |          |        |        |        |          |        | 3      |        |          |        |        |        |
| Wave B (4 units, 5 hospitals)  |          |        |        | Z      | Z        | Z      | B      | B      | S        | R      | F      | F      | F        | F      |        |        |
| Waiting hospitals start        |          |        |        |        |          |        |        |        |          |        |        |        |          |        | 2-3    |        |
| Hospitals starting BridgeBP    |          |        |        |        | 3        |        |        |        | 2-3      |        | 3      |        |          |        | 2-3    |        |
| Home visits/month (limit 120)  |          |        | 60     | 60     |          |        | 104    | 104    | 64       | 64     | 42     | 42     | 42       | 42     |        |        |
| Safety monitoring board        |          | X      |        | X      |          | X      |        | X      |          | X      |        | X      |          | X      |        | X      |
| Last visits, analysis, report  |          |        |        |        |          |        |        |        |          |        |        |        |          |        | X      | X      |

Z = record-system freeze (wave A to 4 June 2027; wave B 7 November 2027 to 5 May 2028). B = baseline births. S = BridgeBP starts in assigned hospitals. R = settling period, births not counted. F = follow-up births. Home visits are shown by quarter of birth and run about six weeks later.

**Starting hospitals.** Starting a hospital takes the BridgeBP nursing team a full quarter: building the order set, training every postpartum nurse on every shift, and working beside them through the first weeks. The team can do three hospitals in a quarter and not four. The design never asks for more than three, whichever hospitals are drawn. The settling quarter lets enrollment pass 80%, which took four months in the pilot, before follow-up births are counted.

**The new electronic record.** All PUHS birth hospitals move to one record, OneChart, on 6 March 2027 (wave A) or 5 February 2028 (wave B). For 90 days before and after, no hospital may change order sets or start a clinical program. Data charted before the move do not carry over, and the new system prompts for extra readings. Comparing a hospital before and after its move would therefore mislead. We collect baseline and follow-up after the move at every unit and compare units only within a wave, so the new system affects both groups alike. The list of qualifying patients takes two weeks to build once a freeze ends. That makes it ready in June 2027 for wave A and May 2028 for wave B, before baseline births begin on 1 July of each year.

**Enough patients, enough visits.** The smallest unit, Elk Neck, had 163 qualifying patients in 2025. At 81% completion that allows about 132 visits a year against a target of 120, and 66 in six months against 60. That margin of about 10% has to cover patients who are under 18 or live out of state. Examiners can complete 120 visits a month across the state. Our busiest stretch, for births from July to December 2028, needs about 104. This scope fits under the award ceiling with no supplement.


… (the rest is in the original file)
