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
