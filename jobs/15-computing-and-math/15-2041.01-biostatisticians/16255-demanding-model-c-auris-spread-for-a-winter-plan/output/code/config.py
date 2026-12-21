"""Everything you might need to change is here."""
import pandas as pd
D = pd.Timestamp
# ---- calendar (options workbook, Calendar tab)
PLAN_FROM, PLAN_TO = D('2026-11-02'), D('2027-03-31')        # window the $150,000 has to cover
MONTHLY = [D(x) for x in ['2026-11-03', '2026-12-01', '2026-12-29', '2027-01-26', '2027-02-23', '2027-03-30']]
EXTRA = [D(x) for x in ['2026-11-17', '2026-12-15', '2027-01-12', '2027-02-09', '2027-03-09']]
START = dict(rule=D('2026-11-02'), team=D('2026-11-16'), clean=D('2026-11-02'), chg=D('2026-11-02'),
             door=D('2026-11-02'), pause=D('2026-11-02'))
# ---- prices (options workbook, Unit costs tab)
SWAB = 58+9; AIDE_HR = 33.5; EVS_HR = 24.5; EVS_PRODUCT = 38; CHG_DAY = 4.10; PREC_DAY = 21.5
PRICING_CENSUS = {'Bluff': 32, 'River': 31}; LOST_MARGIN = 265000; BUDGET = 150000
# ---- October headcount on precautions, already in the operating budget. None = take the number of residents
# in the building with a sign up on the last day of the census export.
OCT_HEADCOUNT = 15
# ---- effects (SEWLIC v3): Beta distributions whose middle and 95% range match the sheet
EFF = dict(precautions=(.45, .30, .60), team=(.75, .60, .85), clean=(.20, .05, .35))
CHG_EFFECT = 0.0       # no C. auris evidence supplied; tested separately at the vendor's 0.44
BEDS = {'Bluff': 34, 'River': 36}
# ---- for the rerun after the January survey: once the plan is running, set these so the fit estimates
# a separate 'change in spread since the plan started' and the projection carries that forward
# in place of the SEWLIC figures for whatever is listed in IN_PLACE.
PLAN_LIVE_FROM = None  # e.g. D('2026-11-16')
IN_PLACE = ['team']    # what is actually running: any of 'team', 'clean'
