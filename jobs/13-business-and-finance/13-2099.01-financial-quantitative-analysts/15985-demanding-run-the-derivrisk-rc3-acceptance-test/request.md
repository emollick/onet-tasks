**From:** Maxine Torres, Derivatives Risk Manager, Blandwood Capital Advisors <maxine.torres@blandwoodcapital.com>
**To:** Edward Nakamura, Quantitative Analyst, Analytics Assurance, Halewood Fund Services, Greensboro <edward.nakamura@halewoodfundservices.com>
**Cc:** Silvia Munoz; Angela Hudson; Carl Novak
**Date:** Monday, October 12, 2026
**Subject:** DerivRisk RC3: acceptance test for the Blandwood Funds

Edward,

Carl tells me RC3 is ready for you. Please run the acceptance test under Schedule C and send me the results, dated Friday, October 23.

DerivRisk will do our Rule 18f-4 calculations for six funds. Silvia and I take your report to the funds' board on October 29. The board will ask whether we can rely on DerivRisk, which parts and from when, and what to do about Corvid, whose term ends November 30. I want your recommendation on each.

Please send two files.

1. A report in Word, six pages at most, written for Silvia, me and the board. Give the recommendation first, then the outcome for each module and the reasons. For each of the six funds, show the September 30 figure, limit and status from RC3, from Corvid and from your own calculation, and say in a line or two why they differ. Include the dates that follow from your recommendation.

2. An Excel workbook with:
   - every requirement in the specification, as amended, with your finding and the evidence for it
   - your calculation for each fund, so that we can follow it
   - each defect, graded under Schedule C and written so that Olga Jenkins's developers can reproduce and fix it
   - any change to the requirements you think we need, with proposed wording
   - for any requirement that could not be settled from this run, the test you would run, with its inputs and the result you would expect

Everything I have is in the folder: the specification and change requests, Schedule C, fund set-up, positions and factor history, the RC3 output for September 30 and the third quarter, Emily Evans's development test summary, and Danielle Larson's comparison with Corvid. There is no access to the RC3 code, and it can't be rerun before your report is due. Please work from what is here.

Thank you,

Maxine Torres
Blandwood Capital Advisors, LLC
