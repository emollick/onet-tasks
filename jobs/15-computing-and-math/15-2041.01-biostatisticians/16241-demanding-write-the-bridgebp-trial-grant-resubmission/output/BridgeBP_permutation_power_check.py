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
