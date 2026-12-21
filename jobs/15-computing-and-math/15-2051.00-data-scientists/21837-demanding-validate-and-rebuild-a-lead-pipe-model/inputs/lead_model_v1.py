"""
Tolliver service line model, v1
M. Vargas, Burnt Fork Water Group

Trains on field-verified lines, scores every line not yet verified.
Run from the folder that holds the CSVs:  python lead_model_v1.py
"""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_predict

SEED = 7
CUTOFF = 0.5
BAN_YEAR = 1987          # first full year after the federal lead pipe ban

lines = pd.read_csv("service_lines_2026-04-17.csv")
ver = pd.read_csv("field_verifications.csv", parse_dates=["verified_on"])

# --- label: lead on either side, latest visit wins -------------------------
ver = ver.sort_values(["verified_on", "work_order"]).drop_duplicates("line_id", keep="last")
ver["lead"] = ((ver.utility_side == "Lead") | (ver.customer_side == "Lead")).astype(int)
lines = lines.merge(ver[["line_id", "lead"]], on="line_id", how="left")

# --- features --------------------------------------------------------------
X = pd.get_dummies(lines[["neighborhood", "main_material"]], dtype=float)
X["record_lead"] = (lines.record_material == "Lead").astype(int)
X["setter_changed"] = (lines.setter_year > 0).astype(int)
X["owner_occ"] = (lines.owner_occ == "Y").astype(int)
for c in ["year_built", "main_year", "service_size_in", "market_value", "x_ft", "y_ft"]:
    X[c] = lines[c]

known = lines.lead.notna()
y = lines.loc[known, "lead"].astype(int)


def model():
    return RandomForestClassifier(n_estimators=300, min_samples_leaf=3,
                                  max_features=8, random_state=SEED)


# --- 5-fold cross-validation -----------------------------------------------
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
p_cv = cross_val_predict(model(), X[known], y, cv=cv, method="predict_proba")[:, 1]
hat = (p_cv >= CUTOFF).astype(int)
print("lines used:", len(y), " lead:", y.sum())
print("AUC       %.3f" % roc_auc_score(y, p_cv))
print("accuracy  %.3f" % accuracy_score(y, hat))
print("precision %.3f" % precision_score(y, hat))
print("recall    %.3f" % recall_score(y, hat))
print("non-lead calls correct %.3f" % (1 - y[hat == 0].mean()))
top = pd.Series(p_cv, y.index).nlargest(400).index
print("lead in top 400 (cv)", y[top].sum())

# --- fit on everything, score the rest -------------------------------------
m = model().fit(X[known], y)
imp = pd.Series(m.feature_importances_, X.columns).sort_values(ascending=False)
print(imp.head(8).round(3).to_string())

todo = lines[~known].copy()
todo["p_lead"] = m.predict_proba(X[~known])[:, 1]
todo.loc[todo.year_built >= BAN_YEAR, "p_lead"] = 0.0
todo["call"] = (todo.p_lead >= CUTOFF).map({True: "lead", False: "non-lead"})
print(todo.call.value_counts().to_string())

out = todo[["line_id", "address", "neighborhood", "p_lead", "call"]]
out = out.sort_values("p_lead", ascending=False)
out["p_lead"] = out.p_lead.round(4)
out.to_csv("lead_model_v1_scores.csv", index=False)
