"""Read and clean the Vanderkill input files. Every data decision is made here."""
import os, glob
from functools import partial
import numpy as np
import pandas as pd

V = 48.0                       # reservoir volume, million m3
A = 2.60                       # soft bottom deeper than 10 m, km2
A1, A2 = 1.15, 1.45            # zone 1 (deep basin) and zone 2 (10-14 m), km2
YEARS = np.arange(1989, 2026)
FARM_SHARE = 0.71              # farm fields' share of tributary TP at present (file 06)


def find(folder, prefix):
    hit = sorted(glob.glob(os.path.join(folder, prefix + "*")))
    if not hit:
        raise FileNotFoundError(f"No file starting '{prefix}' in {os.path.abspath(folder)}")
    return hit[0]


def load_profiles(folder):
    """Volume-weighted TP per survey, then month means. Flagged results are dropped, field
    duplicates averaged with their pair, and a missing depth interpolated from its neighbours."""
    d = pd.read_csv(find(folder, "03_"))
    raw = d.assign(y=pd.to_datetime(d.date).dt.year)
    strata = pd.read_excel(find(folder, "04_"), sheet_name="Sampling strata", header=2)
    w = pd.Series(strata.iloc[:, 3].values, index=strata.iloc[:, 0].astype(int))
    ok = d[d.lab_flag.isna() & d.TP_ugL.notna()].copy()
    ok["date"] = pd.to_datetime(ok.date)
    prof = ok.groupby(["date", "depth_m"]).TP_ugL.mean().unstack()
    prof = prof.interpolate(axis=1, limit_direction="both")
    vw = (prof * w).sum(axis=1) / w.sum()
    month = vw.groupby([vw.index.year, vw.index.month]).mean()
    month.index.names = ["year", "month"]
    annual = month.groupby("year").mean()
    info = dict(n_rows=len(d), n_flagged=int(d.lab_flag.notna().sum()),
                n_dup=int((d.sample_type == "FIELD DUP").sum()),
                surface=prof[1].groupby(prof.index.year).mean(),
                naive=raw.groupby("y").TP_ugL.mean(),
                alk=float(d.alkalinity_mgL_CaCO3.mean()),
                alk_low=float(d.alkalinity_mgL_CaCO3.quantile(0.05)))
    return month, annual, info


def _soil_factor(y, icpt, slope, today):
    return (1 - FARM_SHARE) + FARM_SHARE * (icpt + slope * np.asarray(y, float)) / today


def load_soil(folder):
    """Soil test P trend (1990-2025) and the factor that scales tributary load to today's soils."""
    s = pd.read_excel(find(folder, "06_"), sheet_name="Soil test P", header=3)
    yr, stp = s.iloc[:, 0].values.astype(float), s.iloc[:, 2].values.astype(float)
    slope, icpt = np.polyfit(yr, stp, 1)
    today = icpt + slope * 2025
    factor = partial(_soil_factor, icpt=icpt, slope=slope, today=today)
    return dict(years=yr, stp=stp, slope=slope, today=today, factor=factor)


def load_inputs(folder):
    """Monthly flow and tributary load. Grab-sample loads (1989-2004) are scaled by the ratio of
    composite to grab load in the 2005-2007 overlap; the composite record is used from 2005."""
    f = find(folder, "04_")
    d = pd.read_excel(f, sheet_name="Tributary monthly", header=4)
    d.columns = ["y", "m", "site", "meth", "n", "Q", "L"]
    o = d[d.y.between(2005, 2007)].pivot_table(index=["y", "m"], columns="meth", values="L", aggfunc="sum")
    ratio = o.C.sum() / o.G.sum()
    rng = np.random.default_rng(11)
    pick = rng.integers(0, len(o), (4000, len(o)))
    se = (o.C.values[pick].sum(1) / o.G.values[pick].sum(1)).std()
    use = d[(d.y < 2005) | (d.meth == "C")]
    t = use.groupby(["y", "m"])[["Q", "L"]].sum().rename(columns={"L": "Ltrib_raw"})
    w = pd.read_excel(f, sheet_name="Tilford WWTP", header=3)
    w.columns = ["y", "m", "mgd", "mgl", "kg"]
    t["Ltil"] = w.set_index(["y", "m"]).kg
    t["grab"] = (t.index.get_level_values(0) < 2005).astype(float)
    t["Ltrib"] = t.Ltrib_raw * np.where(t.grab == 1, ratio, 1.0)
    mgd25 = w[w.y == 2025].mgd.mean()
    mgl = w[w.y >= 2016].mgl.mean()
    return t, dict(ratio=ratio, se=se, mgd2025=mgd25, mgl=mgl, overlap=o)


def load_cores(folder):
    f = find(folder, "05_")
    c = pd.read_excel(f, sheet_name="Mobile P cores", header=4)
    c.columns = ["y", "id", "zone", "depth", "a", "b", "c", "d"]
    c["M"] = c[["a", "b", "c", "d"]].sum(axis=1)
    g = c.groupby(["y", "zone"]).M.agg(["mean", "sem"]).unstack()
    out = pd.DataFrame({"z1": g["mean"][1], "z2": g["mean"][2], "se1": g["sem"][1], "se2": g["sem"][2]})
    out["M"] = (out.z1 * A1 + out.z2 * A2) / A
    out["se"] = np.hypot(out.se1 * A1, out.se2 * A2) / A
    out["share1"] = out.z1 * A1 / (out.M * A)
    return out


def load_costs(folder):
    """Treatment cost per ML in 2026 dollars against raw-water TP. August-October 2011 (Irene and
    Lee: storm turbidity, not phosphorus) is left out of the fit."""
    f = find(folder, "07_")
    d = pd.read_excel(f, sheet_name="Treatment costs", header=3)
    d.columns = ["y", "m", "ML", "TP", "coag", "pac", "res"]
    ix = pd.read_excel(f, sheet_name="Price index", header=2)
    ix = ix.set_index(ix.columns[0]).iloc[:, 0]
    d["cost26"] = (d.coag + d.pac + d.res) * ix[2026] / d.y.map(ix)
    d["unit"] = d.cost26 / d.ML
    d["storm"] = (d.y == 2011) & d.m.isin([8, 9, 10])
    return d


def load_all(folder="."):
    month, annual, info = load_profiles(folder)
    t, li = load_inputs(folder)
    return dict(tp_month=month, tp_annual=annual, prof=info, t=t, li=li, soil=load_soil(folder),
                cores=load_cores(folder), costs=load_costs(folder))
