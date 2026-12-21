IU CLAIMS EXTRACT - FIELD NOTES
Rosa Arnold, Claims Operations
Pulled April 2, 2026. Status as of March 31, 2026.
File: IU_claims_extract_20260331.csv

WHAT IS IN IT
Every IU claim with a notice date from January 1, 2023 to March 31, 2026.
The pull goes by notice date, so some job losses from late 2022 and the
first quarter of 2026 are in there too.
One row per loan. A borrower with two protected loans has two claims.

FIELDS
claim_no           IUyy-nnnnn, by year of notice. See APPEALS below.
cu_id              Credit union. Names and regions are in Igor's loan file.
loan_type          VEH vehicle, PER personal, CRD credit card.
                   AUT is the old code for VEH. It stopped when we changed
                   systems on August 14, 2023.
plan               STD up to 6 payments, PLUS up to 12.
loss_date          Date of job loss.
notice_date        Date we were told.
naics2             Employer's industry, 2-digit NAICS.
layoff_event       Set when the job loss was part of a mass layoff we logged.
decision           APPROVED, DENIED, PENDING, or NOPAY (back at work inside
                   the 30-day waiting period, nothing payable).
decision_date      Blank if pending.
monthly_pmt        Loan payment being cancelled, dollars.
payments_made      Number of payments cancelled through March 31, 2026.
last_payment_date  Date the latest one posted.
status             OPEN, CLOSED or PENDING.
close_reason       See below.
close_date         For RTW and NOCERT this is the date the next
                   certification was due, which is when we find out.

CLOSE REASONS, APPROVED CLAIMS
RTW      Returned to work
NOCERT   Monthly certification not sent in
MAX      Plan maximum reached
PAYOFF   Loan paid off or refinanced
DEATH    Borrower died (moves to the life benefit)

CLOSE REASONS, NOTHING PAID
RTW-WP   Returned to work in the waiting period
VOLQ     Quit
CAUSE    Fired for cause
SEAS     Seasonal or contract job ended
SELF     Self-employed
EXCL90   Job loss in the first 90 days of protection
LATE     Notice more than 90 days after job loss
NODOC    Paperwork never completed

APPEALS
When a denial is overturned the claim is entered again with -A on the end
of the number. The first row stays in the system as DENIED. The -A row is
the one that stands. There are 15 of these.

LAYOFF EVENTS
ML-2302  Oilfield services layoffs, west Houston, February 2023
ML-2405  Neches Olefins plant closing, Port Arthur, May 2024
ML-2410  Industrial contractor layoffs, Lake Charles area, fall 2024
ML-2507  Distribution center closing, I-35 corridor, July 2025
