"""
Pantry Household Survey 2026: analysis for the Harlem River Pantry Network
==========================================================================
Run:   python pantry_analysis.py [inputs_folder] [output_folder]
Needs: pandas, numpy, scipy, openpyxl
Reads: pantry_survey_2023.csv, pantry_survey_2026.csv, pantry_roster.xlsx,
       household_visit_log.xlsx, field_session_log_2026.xlsx
Writes: pantry_tables_2026.xlsx (all tables) and prints the memo numbers.

METHOD IN BRIEF
1. The final weights (WTFINAL, WT_FINAL) add to VISITS, not households. A household that
   came four times had four chances to be interviewed. So each interview's weight is divided
   by the household's visits to network pantries in the past four weeks (own pantry counting
   today, plus other network pantries; code 97, "not on the card", is not a network pantry).
       households = sum( weight / visits )
   The 2023 report instead divided total visits by the visit-weighted mean number of visits,
   which over-counts frequent visitors and understates households.
   2023 asked for times "besides today", 2026 "counting today": 1 is added in 2023.
2. "Don't know" on own visits (98): dropped from household estimates; the other weights in the
   same size group are scaled up to the visits logged there.
3. 38 interviews by interviewer 16 on or after May 20, 2026 are left out (see checks). The
   pantry's other weights are scaled so it still adds to its logged visits.
4. Food security: USDA six-item form, 5-6 affirmed = very low. 2023 and 2026 Form A use a
   12-month period. 2026 Form B uses 30 days and is never pooled or compared with 2023.
5. Margins of error: 95%, Taylor linearization, t distribution. Large pantries were all
   included, so each is its own stratum and the interview session is the sampling unit.
   Elsewhere size group is the stratum and pantry the unit. No finite population correction
   (errs on the wide side). Changes allow for the same pantries being in both rounds.
"""
import sys, os
import numpy as np, pandas as pd
from scipy import stats
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

IN  = sys.argv[1] if len(sys.argv) > 1 else "inputs"
OUT = sys.argv[2] if len(sys.argv) > 2 else "output"
P = lambda f: os.path.join(IN, f)

# ------------------------------------------------------------------ 1. read
r23 = pd.read_csv(P("pantry_survey_2023.csv"))
r26 = pd.read_csv(P("pantry_survey_2026.csv"))
roster = pd.read_excel(P("pantry_roster.xlsx"), header=3)
roster = roster[pd.to_numeric(roster["ID"], errors="coerce").notna()].copy()
roster["ID"] = roster["ID"].astype(int); roster = roster.set_index("ID")
vis = pd.read_excel(P("household_visit_log.xlsx"), sheet_name="Survey periods", header=2)
vis = vis[pd.to_numeric(vis["ID"], errors="coerce").notna()].copy()
vis["ID"] = vis["ID"].astype(int); vis = vis.set_index("ID")
vis = vis.rename(columns={vis.columns[2]: "v23", vis.columns[3]: "v26"})[["v23", "v26"]].astype(float)
slog = pd.read_excel(P("field_session_log_2026.xlsx"), header=3)

ORIG32 = list(range(101, 133))
EVE10  = [i for i in ORIG32 if pd.notna(roster.loc[i, "Evening hours since"])]   # the ten that added evenings
OTH22  = [i for i in ORIG32 if i not in EVE10]
assert len(EVE10) == 10
PROFILE = [("work", "Adult worked for pay last week"), ("kid", "Child under 18"),
           ("senior", "Member 60 or older"), ("new", "First used a food pantry in past 12 months"),
           ("snap", "Got SNAP last month")]

# ------------------------------------------------------------------ 2. one layout for both rounds
def tidy(raw, yr):
    if yr == 2023:
        c = dict(id="RESPID", pantry="SITE", size="STRAT", session="SESSION", w="WTFINAL", first="V1_FIRSTCAME",
                 n18="V5_UNDER18", n60="V6_60PLUS", work="V7_WORKED", snap="V8_SNAP")
        own = raw.V2_OTHERTIMES.where(raw.V2_OTHERTIMES != 98) + 1          # "besides today" -> add today
        oth = [("V3A_SITE","V3A_TIMES"),("V3B_SITE","V3B_TIMES"),("V3C_SITE","V3C_TIMES")]
        fs = ["HH3","HH4","AD1","AD1A","AD2","AD3"]; form = pd.Series("A", index=raw.index); iv = raw.INTID
    else:
        c = dict(id="CASEID", pantry="PANTRY", size="STRATUM", session="SESSION", w="WT_FINAL", first="Q4_FIRST",
                 n18="Q8_N18", n60="Q9_N60", work="Q10_WORK", snap="Q11_SNAP")
        own = raw.Q5_VISITS.where(raw.Q5_VISITS != 98)                      # already counts today
        oth = [("Q6A_ID","Q6A_N"),("Q6B_ID","Q6B_N"),("Q6C_ID","Q6C_N")]
        fs = ["FS1","FS2","FS3","FS4","FS5","FS6"]; form = raw.FORM; iv = raw.INTNO
    d = pd.DataFrame({k: raw[v] for k, v in c.items() if k in ("id","pantry","size","session","w")})
    d["yr"], d["form"], d["int"], d["own"] = yr, form, iv, own
    def visits(group):                                      # visits to any pantry in `group`
        t = own.where(raw[c["pantry"]].isin(group))
        for i, n in oth: t = t + raw[n].where(raw[i].isin(group), 0).fillna(0)
        return t
    d["m"], d["m32"] = visits(list(range(101, 139))), visits(ORIG32)
    d["mEve"], d["mOth"] = visits(EVE10), visits(OTH22)
    d["work"], d["snap"] = (raw[c["work"]] == 1)*1., (raw[c["snap"]] == 1)*1.
    d["kid"], d["senior"], d["new"] = (raw[c["n18"]] > 0)*1., (raw[c["n60"]] > 0)*1., (raw[c["first"]] == 1)*1.
    often = raw[fs[3]].isin([1, 2])
    if yr == 2026: often = often.where(raw.FORM == "A", raw[fs[3]] >= 3)     # Form B: 3+ days of 30
    score = (raw[fs[0]].isin([1,2])*1 + raw[fs[1]].isin([1,2]) + (raw[fs[2]]==1) + often
             + (raw[fs[4]]==1) + (raw[fs[5]]==1))                            # don't know = not affirmed
    d["vlfs"], d["high"] = (score >= 5)*1., (score <= 1)*1.; d["low"] = 1 - d.vlfs - d.high
    d["all"] = 1.
    return d

d23, d26_all = tidy(r23, 2023), tidy(r26, 2026)
hhmm = lambda s: s.str[:2].astype(int)*60 + s.str[3:].astype(int)
r26["DUR"] = hhmm(r26.TEND) - hhmm(r26.TSTART)
SET_ASIDE = (r26.INTNO == 16) & (r26.IDATE >= "2026-05-20")

def prepare(d, drop=None, by=("pantry",)):
    """Drop set-aside cases, rescale to logged visits, build wk = weight for cases with a known visit count."""
    by = list(by); c = d if drop is None else d[~drop]; c = c.copy()
    f = (d.groupby(by).w.sum() / c.groupby(by).w.sum()).rename("f")
    c = c.join(f, on=by); c["w"] *= c.f
    H, K = c.groupby("size").w.sum(), c[c.m.notna()].groupby("size").w.sum()
    c["wk"] = np.where(c.m.notna(), c.w * c["size"].map(H / K), 0.)
    return c

# ------------------------------------------------------------------ 3. estimators and margins of error
def units(d):
    L = d["size"] == "L"; y = d.yr.astype(str)
    st = np.where(L, "L" + d.pantry.astype(str) + "_" + y, d["size"])
    pu = np.where(L, d.pantry.astype(str) + "." + d.session.astype(str) + "_" + y, d.pantry.astype(str))
    return pd.DataFrame({"st": st, "pu": pu}, index=d.index)

def result(est, parts, n=None):
    """parts = list of (data, linearized score). Same pantry in two rounds is one unit, so covariance is kept."""
    z = pd.concat([units(d).assign(z=np.asarray(s)) for d, s in parts]).groupby(["st","pu"]).z.sum().reset_index()
    v = df = 0
    for _, g in z.groupby("st"):
        k = len(g); v += k/(k-1)*((g.z - g.z.mean())**2).sum(); df += k-1
    se = v**.5; t = stats.t.ppf(.975, df)
    return dict(est=est, se=se, moe=t*se, lo=est-t*se, hi=est+t*se, p=2*stats.t.sf(abs(est)/se, df), n=n, df=df)

def control(d, z):      # weights are tied to logged visits by size group: keep only the variation that leaves
    r = (z / d.wk.where(d.wk > 0)).fillna(0.)
    return (r - (r*d.wk).groupby(d["size"]).transform("sum") / d.groupby("size").wk.transform("sum")) * d.wk

def tot(d, y="all", mult="m", dom=None):                       # number of households
    u = (d.wk / d[mult]).fillna(0.) * d[y] * (1. if dom is None else dom)
    return u.sum(), control(d, u)

def shr(d, y, mult="m", dom=None):                             # share of households (mult=None: share of visits)
    u = ((d.wk / d[mult]).fillna(0.) if mult else d.w.copy()) * (1. if dom is None else dom)
    p = (u*d[y]).sum()/u.sum(); z = u*(d[y]-p)/u.sum()
    return p, (control(d, z) if mult else z), int((u > 0).sum())

lev = lambda d, s: result(s[0], [(d, s[1])], s[2] if len(s) > 2 else None)
def chg(dn, sn, do, so): return result(sn[0]-so[0], [(dn, sn[1]), (do, -so[1])])
def ratio(dn, sn, do, so):
    r = result(np.log(sn[0]/so[0]), [(dn, sn[1]/sn[0]), (do, -so[1]/so[0])])
    return dict(est=sn[0]/so[0]-1, lo=np.exp(r["lo"])-1, hi=np.exp(r["hi"])-1, p=r["p"])

def analyse(new, old):
    R = {}; A = (new.form == "A")*1.
    N3, N6, N32 = tot(old), tot(new), tot(new, mult="m32")
    n3, n6 = int((old.wk > 0).sum()), int((new.wk > 0).sum())
    R["N23"], R["N26"] = lev(old, (*N3, n3)), lev(new, (*N6, n6))
    R["N26_32"] = lev(new, (*N32, int(new.m32.notna().sum())))
    R["Nnewonly"] = lev(new, (N6[0]-N32[0], N6[1]-N32[1], n6))
    R["dN"], R["dN32"] = chg(new, N6, old, N3), chg(new, N32, old, N3)
    R["gN"], R["gN32"] = ratio(new, N6, old, N3), ratio(new, N32, old, N3)
    for y, _ in PROFILE + [("vlfs",0),("low",0),("high",0)]:
        dm = A if y in ("vlfs","low","high") else None
        s3, s6, s32 = shr(old, y), shr(new, y, dom=dm), shr(new, y, "m32", dm)
        R[y+"23"], R[y+"26"], R[y+"d"] = lev(old, s3), lev(new, s6), chg(new, s6, old, s3)
        R[y+"26_32"], R[y+"d_32"] = lev(new, s32), chg(new, s32, old, s3)
        # numbers of households with the characteristic (Form A rate applied to all households)
        c3 = (N3[0]*s3[0], N3[0]*s3[1] + s3[0]*N3[1]); c6 = (N6[0]*s6[0], N6[0]*s6[1] + s6[0]*N6[1])
        R[y+"C23"], R[y+"C26"], R[y+"Cd"] = lev(old, (*c3, s3[2])), lev(new, (*c6, s6[2])), chg(new, c6, old, c3)
    c3 = (N3[0]-tot(old,"snap")[0], N3[1]-tot(old,"snap")[1]); c6 = (N6[0]-tot(new,"snap")[0], N6[1]-tot(new,"snap")[1])
    R["nosnapC23"], R["nosnapC26"], R["nosnapCd"] = lev(old,(*c3,n3)), lev(new,(*c6,n6)), chg(new,c6,old,c3)
    # evening hours
    G = {}
    for g, ids, mult in (("eve", EVE10, "mEve"), ("oth", OTH22, "mOth")):
        D3, D6 = old.pantry.isin(ids)*1., new.pantry.isin(ids)*1.
        s3, s6 = shr(old,"work",mult,D3), shr(new,"work",mult,D6); G[g] = (s3, s6)
        R[g+"23"], R[g+"26"], R[g+"d"] = lev(old,s3), lev(new,s6), chg(new,s6,old,s3)
        t3, t6 = tot(old,"work",mult,D3), tot(new,"work",mult,D6)
        R[g+"C23"], R[g+"C26"], R[g+"gC"] = lev(old,(*t3,s3[2])), lev(new,(*t6,s6[2])), ratio(new,t6,old,t3)
    e, o = G["eve"], G["oth"]
    R["did"] = result((e[1][0]-e[0][0])-(o[1][0]-o[0][0]), [(new, e[1][1]-o[1][1]), (old, -(e[0][1]-o[0][1]))])
    E6 = new.pantry.isin(EVE10)
    sE, sD = shr(new,"work","mEve",(E6 & (new.session==3))*1.), shr(new,"work","mEve",(E6 & (new.session<3))*1.)
    R["sesE"], R["sesD"], R["sesDiff"] = lev(new,sE), lev(new,sD), result(sE[0]-sD[0], [(new, sE[1]-sD[1])])
    R["dayd"] = chg(new, sD, old, e[0])
    return R

old = prepare(d23); new = prepare(d26_all, SET_ASIDE); R = analyse(new, old)
keep_all = prepare(d26_all)

# evening sessions re-weighted to the share of weekly sessions that are evenings (from roster)
ev2 = new.copy()
for p_ in set(ev2.pantry) & set(EVE10):
    nights = len(roster.loc[p_, "Evening schedule"].split(" ")[:-1]); e_ = nights/(nights+roster.loc[p_, "Open days per week"])
    i = ev2.pantry == p_; s = i & (ev2.session == 3); W = ev2.loc[i,"w"].sum()
    fE, fD = e_*W/ev2.loc[s,"w"].sum(), (1-e_)*W/ev2.loc[i & ~s,"w"].sum()
    ev2.loc[s,"w"] *= fE; ev2.loc[i & ~s,"w"] *= fD
ev2 = prepare(ev2.drop(columns="f"))
SCEN = [("Main analysis: 38 interviews left out", R),
        ("All 1,167 interviews kept (not recommended)", analyse(keep_all, old)),
        ("All 59 interviews by interviewer 16 left out", analyse(prepare(d26_all, r26.INTNO == 16), old)),
        ("38 left out, remaining weights rescaled within session instead of within pantry", analyse(prepare(d26_all, SET_ASIDE, ("pantry","session")), old)),
        ("38 left out, evening sessions weighted by evenings per week on the roster", analyse(ev2, old))]

# ------------------------------------------------------------------ 4. single pantries (Q5)
rows = []
for i in roster.index:
    g = new[(new.pantry==i) & (new.form=="A") & new.own.notna()]
    h = old[(old.pantry==i) & old.own.notna()]; b = new[(new.pantry==i) & (new.form=="B") & new.own.notna()]
    if len(g) == 0: rows.append((i, 0) + (np.nan,)*6); continue
    f = lambda x: ((x.w/x.own)*x.vlfs).sum()/(x.w/x.own).sum()
    u = g.w/g.own; p = f(g); k = len(g); se = (k/(k-1)*((u*(g.vlfs-p)/u.sum())**2).sum())**.5
    rows.append((i, k, p, se, stats.t.ppf(.975,k-1)*se, u.sum()**2/(u**2).sum(), f(h) if len(h) else np.nan, f(b)))
PT = pd.DataFrame(rows, columns=["id","n","p","se","moe","neff","p23","pB"]).set_index("id"); S = PT[PT.n > 0]
w_ = 1/S.se**2; Q = (w_*(S.p-(w_*S.p).sum()/w_.sum())**2).sum(); Qdf = len(S)-1; Qp = stats.chi2.sf(Q, Qdf)
# Chance of a true top-ten place: estimates are first pulled toward the average in line with how noisy they are
tau2 = max(0, (Q-Qdf)/(w_.sum()-(w_**2).sum()/w_.sum())); wr = 1/(S.se**2+tau2); mu = (wr*S.p).sum()/wr.sum()
B_ = tau2/(tau2+S.se**2); post, psd = mu+B_*(S.p-mu), (B_*S.se**2)**.5
rng = np.random.default_rng(2026); sim = rng.normal(post.values, psd.values, (20000, len(S)))
ptop = pd.Series((sim.argsort(1).argsort(1) >= len(S)-10).mean(0), index=S.index)
cut = np.sort(S.p)[::-1][9:11].mean(); overlap = int(((S.p-S.moe < cut) & (S.p+S.moe > cut)).sum())
deff = (S.n/S.neff).mean(); need = 1.96**2*.25/.10**2*deff
NOISE = dict(Q=Q, df=Qdf, p=Qp, sure=int((ptop >= .95).sum()), overlap=overlap, rAB=S.p.corr(S.pB), r23=S.p.corr(S.p23),
             lo=S.p.min(), hi=S.p.max(), moelo=S.moe.min(), moehi=S.moe.max(), nlo=int(S.n.min()), nhi=int(S.n.max()), need=need)

# ------------------------------------------------------------------ 5. workbook
wb = Workbook(); wb.remove(wb.active)
HF, HB = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F3864")
thin = Side(style="thin", color="BFBFBF")
PCT, PTS, NUM, DEC = '0.0%', '+0.0;-0.0;0.0', '#,##0', '0.000'
class Sheet:
    def __init__(s, name, title, notes=(), widths=()):
        s.ws = wb.create_sheet(name); s.r = 1; s.ws.sheet_view.showGridLines = False
        s.ws.cell(1,1,title).font = Font(name="Calibri", bold=True, size=14, color="1F3864"); s.r = 2
        for n in notes: s.note(n)
        for i, w in enumerate(widths, 1): s.ws.column_dimensions[get_column_letter(i)].width = w
        s.ws.page_setup.orientation = "landscape"; s.ws.page_setup.fitToWidth = 1; s.ws.page_setup.fitToHeight = 0
        s.ws.sheet_properties.pageSetUpPr.fitToPage = True; s.r += 1
    def note(s, t): s.ws.cell(s.r,1,t).font = Font(name="Calibri", italic=True, color="404040"); s.r += 1
    def head(s, t): s.ws.cell(s.r,1,t).font = Font(name="Calibri", bold=True, size=12, color="1F3864"); s.r += 1
    def table(s, cols, rows, fmts=None, bold=()):
        for j, c in enumerate(cols, 1):
            x = s.ws.cell(s.r,j,c); x.font, x.fill = HF, HB; x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j==1 else "center")
        s.ws.row_dimensions[s.r].height = 80 if max(len(str(c)) for c in cols[1:])>40 else 48 if max(len(str(c)) for c in cols[1:])>24 else 32; s.r += 1
        for k, row in enumerate(rows):
            for j, v in enumerate(row, 1):
                if isinstance(v, (float, np.floating)) and np.isnan(v): v = None
                if isinstance(v, np.generic): v = v.item()
                x = s.ws.cell(s.r,j,v); x.border = Border(bottom=thin)
                f = (fmts[k] if fmts and isinstance(fmts[0], (list,tuple)) else fmts)
                if f and f[j-1] and isinstance(v,(int,float)): x.number_format = f[j-1]
                if isinstance(v,str): x.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left")
                if k in bold: x.font = Font(name="Calibri", bold=True)
            s.r += 1
        s.r += 1
pt = lambda x: 100*x
def sig(p): return "Yes" if p < .05 else "No"

readme = Sheet("Read me", "Pantry Household Survey 2026: tables behind the findings memo", widths=(34,110))
readme.table(["Item","What it says"], [
 ["Files used","Survey files 2023 (898 interviews) and 2026 (1,167), pantry roster, visit log, field session log, questionnaires, codebook, 2023 report, sampling note."],
 ["Interviews used, 2026",f"{len(new):,} of 1,167. 38 interviews are left out after data checks. See 'Data checks'."],
 ["Interviews used, 2023",f"898. Household estimates use the {int(old.m.notna().sum())} that gave a number of visits. In 2026, {int(new.m.notna().sum()):,} did."],
 ["Percent of households","Final weights add to visits. Here each weight is divided by the household's visits to network pantries in four weeks, so every household counts once."],
 ["Why 2023 figures changed","The 2023 report counted visits, not households. See '2023 corrected'."],
 ["Margin of error","95 percent, plus or minus. Reflects weights and clustering by pantry and session. Changes allow for the same pantries being in both years."],
 ["Clear change?","'Yes' means the change is larger than its margin of error."],
 ["Percentage points","Changes between two percentages are in points, not percent."],
 ["Very low food security","USDA six-item form, 5 or 6 of 6 answers affirmed. Don't know = not affirmed, as in 2023. 12-month questions only: all of 2023 and Form A in 2026."],
 ["How made","Every figure is written by pantry_analysis.py."]])
memo_sheet = Sheet("Memo numbers", "Every survey number in the memo and where it comes from",
   ["Rounded in the memo. Counts of households are rounded to the nearest 100."], (70,14,14,14,14,12,22))

# Q1
q1 = Sheet("Q1 Households", "Question 1. Different households served in four weeks",
  ["May 1-28, 2023 and May 4-31, 2026. A household counts once however many times it came or pantries it used."], (62,14,14,14,14,12,14))
q1.head("Number of households")
q1.table(["Measure","Estimate","Margin of error (+/-)","Low","High","Interviews"],
 [[l, R[k]["est"],R[k]["moe"],R[k]["lo"],R[k]["hi"],R[k]["n"]] for l,k in (
  ("2023, all 32 pantries (corrected)","N23"),("2026, all 38 pantries","N26"),
  ("2026, households that used any of the original 32 pantries","N26_32"),
  ("2026, households that used only the six new pantries","Nnewonly"),
  ("Change, all pantries","dN"),("Change, original 32 pantries only","dN32"))],
 [None,NUM,NUM,NUM,NUM,NUM])
q1.head("Growth since 2023")
vo = vis.loc[ORIG32]
q1.table(["Measure","Growth","Low","High","Clear change?"],
 [["Households, all pantries",R["gN"]["est"],R["gN"]["lo"],R["gN"]["hi"],sig(R["gN"]["p"])],
  ["Households, original 32 pantries only",R["gN32"]["est"],R["gN32"]["lo"],R["gN32"]["hi"],sig(R["gN32"]["p"])],
  ["Visits logged, all pantries",vis.v26.sum()/vis.v23.sum()-1,None,None,"Full count"],
  ["Visits logged, original 32 pantries only",vo.v26.sum()/vo.v23.sum()-1,None,None,"Full count"]],[None,PCT,PCT,PCT,None])
q1.head("How the estimate is built, by size group")
rr=[]
for yl,d,c in (("2023",old,"v23"),("2026",new,"v26")):
    for s in "LMSN":
        g=d[d["size"]==s]
        if len(g): rr.append([f"{yl} {dict(L='Large',M='Medium',S='Small',N='New')[s]}", g.w.sum(), g.wk.sum()/(g.wk/g.m).sum(), (g.wk/g.m).sum(), len(g), int(g.m.notna().sum())])
    rr.append([f"{yl} All", d.w.sum(), d.wk.sum()/(d.wk/d.m).sum(), (d.wk/d.m).sum(), len(d), int(d.m.notna().sum())])
q1.table(["Year and size group of the pantry where interviewed","Visits logged","Average visits per household","Households","Interviews","Interviews with a visit count"],rr,[None,NUM,'0.00',NUM,NUM,NUM],(3,8))
mean23=(old.m*old.w)[old.m.notna()].sum()/old.w[old.m.notna()].sum(); mean26=(new.m*new.w)[new.m.notna()].sum()/new.w[new.m.notna()].sum()
q1.head("The old method, for comparison only")
q1.note("Dividing visits by this average understates households, because frequent visitors fill more of the line and pull the average up.")
q1.table(["Year","Visits logged","Average visits, frequent visitors over-counted","Old-method households","Interviews"],
 [["2023 (as published)",d23.w.sum(),mean23,42204/mean23,int(old.m.notna().sum())],["2026",new.w.sum(),mean26,new.w.sum()/mean26,int(new.m.notna().sum())]],[None,NUM,'0.00',NUM,NUM])

# Q2
q2 = Sheet("Q2 Who they are","Question 2. Who the households are (percent of households)",["2023 figures are corrected and will not match the 2023 report."],(46,)+(13,)*9)
q2.head("All pantries")
hdr=["Characteristic","2023","Margin (+/-)","2023 interviews","2026","Margin (+/-)","2026 interviews","Change (points)","Margin (+/- points)","Clear change?"]
F=[None,PCT,PCT,NUM,PCT,PCT,NUM,PTS,'0.0',None]
row=lambda l,y,sfx="": [l,R[y+"23"]["est"],R[y+"23"]["moe"],R[y+"23"]["n"],R[y+"26"+sfx]["est"],R[y+"26"+sfx]["moe"],R[y+"26"+sfx]["n"],pt(R[y+"d"+sfx]["est"]),pt(R[y+"d"+sfx]["moe"]),sig(R[y+"d"+sfx]["p"])]
q2.table(hdr,[row(l,y) for y,l in PROFILE],F)
q2.head("Households using the original 32 pantries only (like for like)"); q2.table(hdr,[row(l,y,"_32") for y,l in PROFILE],F)
q2.head("Number of households with each characteristic")
q2.table(["Characteristic","2023","Margin (+/-)","2023 interviews","2026","Margin (+/-)","2026 interviews","Change","Margin (+/-)","Clear change?"],
 [[l,R[y+"C23"]["est"],R[y+"C23"]["moe"],R[y+"C23"]["n"],R[y+"C26"]["est"],R[y+"C26"]["moe"],R[y+"C26"]["n"],R[y+"Cd"]["est"],R[y+"Cd"]["moe"],sig(R[y+"Cd"]["p"])] for y,l in PROFILE+[("nosnap","Did not get SNAP last month")]],
 [None,NUM,NUM,NUM,NUM,NUM,NUM,'+#,##0;-#,##0',NUM,None])

# Q3
q3 = Sheet("Q3 Food security","Question 3. Food security, past 12 months (percent of households)",
 ["2026 uses Form A only (12-month questions, same as 2023). Form B asked about 30 days and cannot be compared with 2023."],(46,)+(13,)*9)
FS=[("high","High or marginal"),("low","Low"),("vlfs","Very low")]
q3.head("All pantries"); q3.table(hdr,[row(l,y) for y,l in FS],F,(2,))
q3.head("Households using the original 32 pantries only"); q3.table(hdr,[row(l,y,"_32") for y,l in FS],F,(2,))
q3.head("Number of households with very low food security")
q3.table(["Measure","2023","Margin (+/-)","2023 interviews","2026","Margin (+/-)","2026 interviews","Change","Margin (+/-)","Clear change?"],
 [["Very low food security",R["vlfsC23"]["est"],R["vlfsC23"]["moe"],R["vlfsC23"]["n"],R["vlfsC26"]["est"],R["vlfsC26"]["moe"],R["vlfsC26"]["n"],R["vlfsCd"]["est"],R["vlfsCd"]["moe"],sig(R["vlfsCd"]["p"])]],[None,NUM,NUM,NUM,NUM,NUM,NUM,'+#,##0;-#,##0',NUM,None])
fa,fb=(new.form=="A")*1.,(new.form=="B")*1.; B=lev(new,shr(new,"vlfs",dom=fb)); PO=lev(new,shr(new,"vlfs"))
q3.head("Why the two forms cannot be combined"); q3.note("A 12-month question always picks up more hardship than a 30-day question. Pooling them hides most of the rise since 2023.")
q3.table(["2026 very low food security","Estimate","Margin (+/-)","Interviews"],[["Form A, 12 months (used)",R["vlfs26"]["est"],R["vlfs26"]["moe"],R["vlfs26"]["n"]],["Form B, 30 days (not comparable with 2023)",B["est"],B["moe"],B["n"]],["Both forms pooled (wrong)",PO["est"],PO["moe"],PO["n"]]],[None,PCT,PCT,NUM])
q3.head("Very low food security by size group of the pantry where interviewed")
rr=[]
for s,l in (("L","Large"),("M","Medium"),("S","Small"),("N","New since 2023")):
    x6=lev(new,shr(new,"vlfs",dom=fa*(new["size"]==s))); x3=lev(old,shr(old,"vlfs",dom=(old["size"]==s)*1.)) if s!="N" else dict(est=None,moe=None,n=None)
    rr.append([l,x3["est"],x3["moe"],x3["n"],x6["est"],x6["moe"],x6["n"]])
q3.table(["Size group","2023","Margin (+/-)","2023 interviews","2026","Margin (+/-)","2026 interviews"],rr,[None,PCT,PCT,NUM,PCT,PCT,NUM]); SZ=rr

# Q4
q4 = Sheet("Q4 Evening hours","Question 4. Households with a working adult, before and after evening hours",
 ["Ten original pantries added evening hours between March 2024 and February 2025. We interviewed at seven of them in both years: 104, 107, 112, 113, 118, 120, 126.",
  "Pantry 136 had evening hours from the day it joined, so it has no 'before' and is not in this comparison."],(60,)+(13,)*8)
H4=["Pantries","2023","Margin (+/-)","2023 interviews","2026","Margin (+/-)","2026 interviews","Change (points)","Margin (+/- points)"]
F4=[None,PCT,PCT,NUM,PCT,PCT,NUM,PTS,'0.0']
def r4(l,g,X=R): return [l]+[X[g+"23"]["est"],X[g+"23"]["moe"],X[g+"23"]["n"],X[g+"26"]["est"],X[g+"26"]["moe"],X[g+"26"]["n"],pt(X[g+"d"]["est"]),pt(X[g+"d"]["moe"])]
q4.head("Share of households with a working adult")
did=lambda X:["Difference between the two changes",None,None,None,None,None,None,pt(X["did"]["est"]),pt(X["did"]["moe"])]
q4.table(H4,[r4("Pantries that added evening hours","eve"),r4("Other original pantries","oth"),did(R)],F4)
q4.head("Who comes when, 2026, at the pantries that added evening hours")
q4.table(["Session","Share with a working adult","Margin (+/-)","Interviews"],[["Evening sessions",R["sesE"]["est"],R["sesE"]["moe"],R["sesE"]["n"]],["Day sessions",R["sesD"]["est"],R["sesD"]["moe"],R["sesD"]["n"]],["Same pantries in 2023 (all day sessions)",R["eve23"]["est"],R["eve23"]["moe"],R["eve23"]["n"]]],[None,PCT,PCT,NUM])
q4.note(f"Evening minus day: {pt(R['sesDiff']['est']):.0f} points, +/- {pt(R['sesDiff']['moe']):.0f}. Day sessions, 2026 minus 2023: {pt(R['dayd']['est']):.0f} points, +/- {pt(R['dayd']['moe']):.0f}."); q4.r+=1
q4.head("Number of households with a working adult (wide margins; for reference)")
q4.table(["Pantries","2023","Margin (+/-)","2026","Margin (+/-)","Growth","Low","High"],[[l,R[g+"C23"]["est"],R[g+"C23"]["moe"],R[g+"C26"]["est"],R[g+"C26"]["moe"],R[g+"gC"]["est"],R[g+"gC"]["lo"],R[g+"gC"]["hi"]] for l,g in (("Pantries that added evening hours","eve"),("Other original pantries","oth"))],[None,NUM,NUM,NUM,NUM,PCT,PCT,PCT])
ve,vn=vis.loc[EVE10].sum(),vis.loc[OTH22].sum()
q4.head("Visits logged in the survey weeks (full count, no margin of error)")
q4.table(["Pantries","2023 visits","2026 visits","Growth"],[["All ten that added evening hours",ve.v23,ve.v26,ve.v26/ve.v23-1],["The other 22 original pantries",vn.v23,vn.v26,vn.v26/vn.v23-1]],[None,NUM,NUM,PCT])
q4.head("The same table if the 38 set-aside interviews were kept (not recommended)"); X=SCEN[1][1]
q4.note("All 38 were at two pantries that added evening hours. Keeping them makes the evening hours look effective.")
q4.table(H4,[r4("Pantries that added evening hours","eve",X),r4("Other original pantries","oth",X),did(X)],F4)

# Q5
q5 = Sheet("Q5 Single pantries","Question 5. Very low food security at single pantries: too uncertain to rank",
 ["Listed in roster order on purpose. These figures must not be used to rank pantries or award money.",
  "12-month questions (2023, and 2026 Form A). Percent of households using that pantry. Session clustering is not included, so true margins are somewhat wider."],(8,52,12,13,14,14,18,16,14))
q5.table(["ID","Pantry","Size group","2026 interviews (Form A)","2026 very low","Margin (+/-)","2026 low to high","Chance it is among the top 10 of the 24","2023 very low"],
 [[i,roster.loc[i,"Pantry"],roster.loc[i,"Size group"][0],int(PT.n[i]),PT.p[i],PT.moe[i],f"{max(0,PT.p[i]-PT.moe[i]):.0%} to {min(1,PT.p[i]+PT.moe[i]):.0%}" if PT.n[i] else "Not interviewed",ptop.get(i,np.nan),PT.p23[i]] for i in roster.index],[None,None,None,NUM,PCT,PCT,None,'0%',PCT])
q5.head("Can the survey tell pantries apart?")
q5.table(["","Test","Result"],[["","Pantries in the network / interviewed / never interviewed","38 / 24 / 14"],
 ["","Differences between the 24 pantries, beyond chance (chi-square)",f"p = {Qp:.2f}"],
 ["","Pantries we can place in the top ten with 95% certainty, after allowing for chance",str(NOISE["sure"])],
 ["","Pantries whose range crosses the 10th/11th place cut-off",f"{overlap} of 24"],
 ["","Correlation, 2026 Form A with 2026 Form B, same pantries",round(NOISE["rAB"],2)],
 ["","Correlation, 2026 with 2023, 20 pantries",round(NOISE["r23"],2)],
 ["","Interviews per pantry needed for a margin of +/- 10 points",f"about {round(need,-1):.0f}"]],[None,None,'0.00'])

al = Sheet("Q5 Sharing options","Question 5. Ways to share $240,000 that do not need a ranking",
 ["Based on visits logged May 4-31, 2026, the only measure we have for all 38 pantries. Visits show how busy a pantry is, not how hungry its households are."],(8,44,12,14,18,18,14))
bud=240000; share=vis.v26/vis.v26.sum(); ds=(share*bud).round().astype(int); ds.iloc[ds.values.argmax()]+=bud-ds.sum(); rk=vis.v26.rank(ascending=False).astype(int)
al.table(["ID","Pantry","Size group","Visits, May 4-31, 2026","Option A: all 38, by share of visits ($)","Option B: ten busiest, $24,000 each ($)","Rank by visits"],
 [[i,roster.loc[i,"Pantry"],roster.loc[i,"Size group"][0],vis.v26[i],int(ds[i]),24000 if rk[i]<=10 else None,int(rk[i])] for i in roster.index]+[[None,"Total",None,vis.v26.sum(),int(ds.sum()),24000*int((rk<=10).sum()),None]],[None,None,None,NUM,NUM,NUM,None],(38,))

# 2023 corrected
co = Sheet("2023 corrected","2023 report: published figures and corrected figures",
 ["Published figures count visits. Corrected figures count each household once. All published figures were reproduced from the 2023 file before correcting."],(46,)+(12,)*12)
pub={"work":(37,37,39,34),"kid":(28,26,31,25),"senior":(53,54,52,53),"new":(19,18,21,16),"snap":(65,65,66,66),"high":(24,25,23,23),"low":(39,37,42,35),"vlfs":(37,38,34,42)}
co.table(["Measure","Published","Corrected","Margin (+/-)","Interviews"],[["Different households served",9570,R["N23"]["est"],R["N23"]["moe"],R["N23"]["n"]]],[None,NUM,NUM,NUM,NUM])
rr=[]
for y,l in PROFILE+FS:
    line=[l]
    for k,s in enumerate(("All","L","M","S")):
        dm=None if s=="All" else (old["size"]==s)*1.; x=lev(old,shr(old,y,dom=dm)); v=shr(old,y,None,dm)[0]
        assert round(100*v+1e-9)==pub[y][k], (y,s,v)
        line+=[pub[y][k]/100,x["est"],x["moe"]]
    rr.append(line)
co.head("Percent of households, by size group of the pantry where interviewed")
co.table(["Characteristic"]+[f"{s}: {c}" for s in ("All","Large","Medium","Small") for c in ("published","corrected","margin (+/-)")],rr,[None]+['0%',PCT,PCT]*4)
co.note("Interviews with a visit count: "+", ".join(f"{l} {int(old[old['size']==s].m.notna().sum())}" for s,l in (("L","Large"),("M","Medium"),("S","Small")))+f", All {int(old.m.notna().sum())}.")
rt=[]
for c,l in (("V15_1","Time in line"),("V15_2","Respect from staff"),("V15_3","Quality of food"),("V15_4","Choice of food")):
    old[c]=(r23[c]>=4)*1.; x=lev(old,shr(old,c)); rt.append([l,shr(old,c,None)[0],x["est"],x["moe"],x["n"]])
co.r+=1; co.head("Ratings: good or very good"); co.table(["Rating","Published basis","Corrected","Margin (+/-)","Interviews"],rt,[None,'0%',PCT,PCT,NUM])

# data checks
dc = Sheet("Data checks","Data checks on the 2026 interviews",["Interviewer 16 is shown by number only. These checks raise a question about the records; they do not prove what happened."],(44,)+(13,)*9)
k26=r26.assign(other=r26.Q6A_ID.notna(),one=r26.Q5_VISITS==1,w=r26.Q10_WORK==1,age=r26.Q22_AGE,grp=np.where(SET_ASIDE,"Interviewer 16, May 20-28 (set aside)",np.where(r26.INTNO==16,"Interviewer 16, before May 20 (kept)","All other interviewers")))
sl=slog.rename(columns={"Pantry ID":"PANTRY","Session":"SESSION"})[["PANTRY","SESSION","Last household served"]]
k26=k26.merge(sl,on=["PANTRY","SESSION"],how="left"); last=k26["Last household served"].map(lambda t:t.hour*60+t.minute)
k26["late"]=hhmm(k26.TSTART)>last; k26["int16"]=SET_ASIDE.values
def chk(g): return [len(g),g.DUR.min(),g.DUR.median(),g.DUR.max(),int(g.late.sum()),g.one.mean(),g.other.mean(),g.w.mean(),f"{g.age.min()}-{g.age.max()}"]
HC=["Interviews by","Interviews","Shortest (min)","Median (min)","Longest (min)","Started after the last household was served","Here once in four weeks","Used another pantry","Working adult","Ages of respondents"]
FC=[None,NUM,NUM,NUM,NUM,NUM,'0%','0%','0%',None]
dc.table(HC,[[g]+chk(x) for g,x in k26.groupby("grp")],FC)
dc.head("Interviewer 16, session by session")
dc.table(HC,[[f"{roster.loc[p,'Pantry']}, session {s}, {x.IDATE.iloc[0]}"]+chk(x) for (p,s),x in sorted(k26[k26.INTNO==16].groupby(["PANTRY","SESSION"]),key=lambda t:t[1].IDATE.iloc[0])],FC)
dc.head("Every interviewer, set-aside interviews excluded"); dc.table(HC,[[f"Interviewer {i}"]+chk(x) for i,x in k26[~k26.int16].groupby("INTNO")],FC)
dc.head("The 38 interviews set aside")
dc.table(["Case","Pantry","Session","Date","Start","End","Minutes","Last household served","Started after that?"],[[x.CASEID,x.PANTRY,x.SESSION,x.IDATE,x.TSTART,x.TEND,x.DUR,x._asdict()["last"],"Yes" if x.late else "No"] for x in k26[k26.int16].assign(last=k26["Last household served"].map(lambda t:t.strftime("%H:%M"))).itertuples(index=False)])
dc.head("Totals"); dc.table(["Check","2023","2026"],[["Weights add to",d23.w.sum(),d26_all.w.sum()],["Visits in the log, survey weeks",vis.v23.sum(),vis.v26.sum()],["Interviews",len(d23),len(d26_all)],["Don't know, number of visits",int(d23.own.isna().sum()),int(d26_all.own.isna().sum())]],[None,NUM,NUM])

# sensitivity
se = Sheet("Sensitivity","Do the answers change under other choices?",widths=(60,)+(13,)*10)
se.table(["Choice","Households 2026","Growth since 2023","SNAP 2026","Working adult 2026","Very low food security 2026","Change in very low (points)","Evening pantries, change in working (points)","Others, change in working (points)","Difference (points)","Margin on difference (+/-)"],
 [[l,X["N26"]["est"],X["gN"]["est"],X["snap26"]["est"],X["work26"]["est"],X["vlfs26"]["est"],pt(X["vlfsd"]["est"]),pt(X["eved"]["est"]),pt(X["othd"]["est"]),pt(X["did"]["est"]),pt(X["did"]["moe"])] for l,X in SCEN],[None,NUM,PCT,PCT,PCT,PCT,PTS,PTS,PTS,PTS,'0.0'],(0,))

# memo numbers
def M(l,x,sheet,kind): 
    f={"n":NUM,"p":PCT,"d":PTS}[kind]; m=100 if kind=="d" else 1
    return [l,x["est"]*m,x.get("moe",np.nan)*m if "moe" in x else None,x["lo"]*m if "lo" in x else None,x["hi"]*m if "hi" in x else None,x.get("n"),sheet],[None,f,'0.0' if kind=="d" else f,f,f,NUM,None]
n32=f"{R['N23']['n']} / {R['N26_32']['n']}"
n_all=f"{R['N23']['n']} / {R['N26']['n']:,}"
def MC(l,x,s,kind,n=n_all): a,b=M(l,x,s,kind); a[5]=n; return a,b
L=[M("Households, 2023 (corrected)",R["N23"],"Q1 Households","n"),M("Households, 2026",R["N26"],"Q1 Households","n"),MC("Increase in households",R["dN"],"Q1 Households","n"),
 MC("Growth in households",R["gN"],"Q1 Households","p"),M("2026 households using an original pantry",R["N26_32"],"Q1 Households","n"),MC("Growth, original 32 pantries",R["gN32"],"Q1 Households","p",n32),MC("Increase, original 32 pantries",R["dN32"],"Q1 Households","n",n32),M("Households using only new pantries",R["Nnewonly"],"Q1 Households","n")]
for y,l in PROFILE: L+=[M(l+", 2023",R[y+"23"],"Q2 Who they are","p"),M(l+", 2026",R[y+"26"],"Q2 Who they are","p"),MC(l+", change (points)",R[y+"d"],"Q2 Who they are","d")]
L+=[M("Households on SNAP, 2023",R["snapC23"],"Q2 Who they are","n"),M("Households on SNAP, 2026",R["snapC26"],"Q2 Who they are","n"),M("Households not on SNAP, 2023",R["nosnapC23"],"Q2 Who they are","n"),M("Households not on SNAP, 2026",R["nosnapC26"],"Q2 Who they are","n"),
 M("Very low food security, 2023",R["vlfs23"],"Q3 Food security","p"),M("Very low food security, 2026",R["vlfs26"],"Q3 Food security","p"),MC("Very low, change (points)",R["vlfsd"],"Q3 Food security","d",f"{R['vlfs23']['n']} / {R['vlfs26']['n']}"),
 MC("Very low, change, original 32 pantries (points)",R["vlfsd_32"],"Q3 Food security","d",f"{R['vlfs23']['n']} / {R['vlfs26_32']['n']}"),
 M("Very low, number of households, 2023",R["vlfsC23"],"Q3 Food security","n"),M("Very low, number of households, 2026",R["vlfsC26"],"Q3 Food security","n"),
 M("Working adult, evening-hours pantries, 2023",R["eve23"],"Q4 Evening hours","p"),M("Working adult, evening-hours pantries, 2026",R["eve26"],"Q4 Evening hours","p"),MC("Change, evening-hours pantries (points)",R["eved"],"Q4 Evening hours","d",f"{R['eve23']['n']} / {R['eve26']['n']}"),
 M("Working adult, other original pantries, 2023",R["oth23"],"Q4 Evening hours","p"),M("Working adult, other original pantries, 2026",R["oth26"],"Q4 Evening hours","p"),MC("Change, other original pantries (points)",R["othd"],"Q4 Evening hours","d",f"{R['oth23']['n']} / {R['oth26']['n']}"),
 MC("Difference between the two changes (points)",R["did"],"Q4 Evening hours","d",f"{R['eve23']['n']+R['oth23']['n']} / {R['eve26']['n']+R['oth26']['n']}"),
 M("Working adult, evening sessions",R["sesE"],"Q4 Evening hours","p"),M("Working adult, day sessions",R["sesD"],"Q4 Evening hours","p"),
 MC("Day sessions, 2026 minus 2023 (points)",R["dayd"],"Q4 Evening hours","d",f"{R['eve23']['n']} / {R['sesD']['n']}")]
for l,v,f,n,s in (("Growth in visits, ten evening-hours pantries",ve.v26/ve.v23-1,PCT,"Full count","Q4 Evening hours"),("Growth in visits, other 22 original pantries",vn.v26/vn.v23-1,PCT,"Full count","Q4 Evening hours"),
 ("Fewest 12-month interviews at a pantry",NOISE["nlo"],NUM,None,"Q5 Single pantries"),("Most 12-month interviews at a pantry",NOISE["nhi"],NUM,None,"Q5 Single pantries"),
 ("Smallest single-pantry margin (+/-)",NOISE["moelo"],PCT,NOISE["nhi"],"Q5 Single pantries"),("Largest single-pantry margin (+/-)",NOISE["moehi"],PCT,NOISE["nlo"],"Q5 Single pantries"),
 ("Pantries whose range crosses the top-ten cut-off",overlap,NUM,"24 pantries","Q5 Single pantries"),("Interviews per pantry for +/- 10 points",round(need,-1),NUM,None,"Q5 Single pantries"),
 ("Option A, smallest share ($)",int(ds.min()),NUM,"Full count","Q5 Sharing options"),("Option A, largest share ($)",int(ds.max()),NUM,"Full count","Q5 Sharing options"),
 ("Interviews used, 2023",len(old),NUM,len(old),"Read me"),("Interviews used, 2026",len(new),NUM,len(new),"Read me"),("Interviews left out, 2026",int(SET_ASIDE.sum()),NUM,int(SET_ASIDE.sum()),"Data checks")):
    L.append(([l,v,None,None,None,n,s],[None,f,None,None,None,NUM,None]))
memo_sheet.table(["Number","Estimate","Margin of error (+/-)","Low","High","Interviews (2023 / 2026)","Sheet"],[a for a,_ in L],[b for _,b in L]); memo_sheet.ws.freeze_panes="B5"
for s in wb.worksheets: 
    for row_ in s.iter_rows():
        for x in row_:
            if x.row<4 or x.value is None or x.fill.fgColor.rgb=="001F3864": continue
            short = not isinstance(x.value,str) or len(x.value)<24
            if x.column>1 and short and x.column_letter!=("B" if s.title.startswith("Q5") else ""): x.alignment=Alignment(horizontal="center",vertical="center")
            elif x.border.bottom.style: x.alignment=Alignment(horizontal="left",vertical="center",wrap_text=True)
wb.properties.creator=""; os.makedirs(OUT,exist_ok=True); wb.save(os.path.join(OUT,"pantry_tables_2026.xlsx"))

if __name__ == "__main__":
    for a,_ in L: print(f"{a[0]:<58}", *(("" if v is None else f"{v:,.3f}" if isinstance(v,float) else str(v)) for v in a[1:6]), sep=" | ")
    print("\nNoise checks, single pantries:", {k:round(float(v),3) for k,v in NOISE.items()})
    nw=(new["size"]=="N")*1.; a_=shr(new,"vlfs",dom=fa*nw); b_=shr(new,"vlfs",dom=fa*(1-nw)); r_=result(a_[0]-b_[0],[(new,a_[1]-b_[1])])
    print("New pantries minus original:",r_["est"],r_["moe"]," highest chance of top ten:",ptop.max(),"tau",tau2**.5)
    print("Size groups:",SZ); print("Form B:",B["est"],"pooled:",PO["est"])
    for l,X in SCEN: print(f"{l[:60]:<60}",*(f"{X[k]['est']:.3f}" for k in ("N26","gN","work26","snap26","vlfs26","vlfsd","eved","othd","did")),f"{X['did']['moe']:.3f}")
