Olga, v3.5 is ready: `GasHedge_MTM_VaR_v3.5.xlsx`, live, set to October 30 on the new settings. **October VaR is AMBER, at 82.9% of the limit.** Please let Debra know before Thursday.

| October 30 | v3.5 official | v3.4 method, no basis deals |
|---|---|---|
| Fair value | $1,680,634 | $2,183,279 |
| HH delta, MMBtu | 11,427,744 | 12,089,957 |
| Zone 3 basis delta, MMBtu | 5,977,802 | n/a |
| 95% 5-day VaR | $4,145,180 (AMBER) | $3,670,303 (GREEN) |

**Why VaR is amber**
- **Market:** on the v3.4 method, VaR rose from $2.56m in September to $3.67m. Daily strip volatility went from 1.5% to 2.1%.
- **Method:** the three-factor method adds $0.58m, because it puts more weight on the sharp moves in late October. The new basis deals add $0.09m. The option changes take off $0.20m.
- Even without the basis deals, VaR would be amber, at 81.1%.

**Fair value:** using each month's own volatility lowers it by $0.62m. The 68.4% front-month figure was overstating the later options.

**Release tests**
- **Test 1:** passes. September reproduces the RunLog within $1 and 1 MMBtu.
- **Test 2:** all steps are on the Release Test tab, ready for Natalie. A separate recalculation outside Excel agrees with every step.
- **Sabal Ridge:** the deal matches the signed confirm. I had no confirm for the other basis deal, G26-018 with Calloway.

**Additions beyond the change request**
- An IN/OUT setting for basis deals on Inputs, needed for test steps 0 to 2.
- A block on Summary showing both methods, since the committee asked to see them. It still prints on one page.
- Three more check cells on Summary. The flat vol now reads from the Curve tab instead of being typed.

**Questions for you**
1. Who carries a basis month between the NYMEX last trade date and the Inside FERC index? On November 30 the model will drop December for Sabal Ridge (465,000 MMBtu) before its index is published. I followed the change request and logged this as issue 15. It doesn't affect October.
2. Is November 10 the right run date? I used the ticket's due date in RunLog and ChangeLog, with R. Richardson as the preparer. Please correct either if needed.
