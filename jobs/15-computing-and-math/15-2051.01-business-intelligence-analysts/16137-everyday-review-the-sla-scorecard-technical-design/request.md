**BI-4182: Peer review of TDD-0417 (Client SLA Scorecard)**

Requested by: Katherine Baker, BI Manager
Opened: Tue Sep 15, 2026
Due: Fri Sep 18, 2026, end of day
Type: Design review

Hey, could you take the peer review on Miguel's design for the Client SLA Scorecard? He's out on leave for a couple of weeks (baby girl, all good) and Bradley's due to start building from it Monday the 21st.

Miguel wrote v0.3 against the old BRD. Christine signed v1.1 the day after he finished, so the design hasn't caught up with that. Beyond that, just go through it properly: does it do what the BRD says, and will it work on the EDW tables we actually have?

He's not around to take comments, so where something needs fixing, please fix it right in the document, SQL and DAX included. Bradley will build exactly what's on the page. Our review guide covers how we log things and the sign-off options.

Abebe pulled the August data for two clients, and Christine's team sent over the scorecards they did by hand for the same two. Run your corrected logic on that extract and fill in the expected results table in 11.2. It should tie to the manual ones. No need for Snowflake, use whatever you like.

What I need back, attached to this ticket:

1. The design as v0.4, Word (.docx), with your changes visible. Track changes is great, but marked some other way is fine too.
2. The review log, filled in on our template (.xlsx), with your outcome at the top so I know if Bradley's good to go Monday.

Thanks!
Katherine

Attached:
- TDD-0417_Client_SLA_Scorecard_v0.3.docx
- BRD-0417_Client_SLA_Scorecard_v1.1_approved.pdf
- BI_design_standards_and_review_guide_v4.pdf
- EDW_data_dictionary_SLA_subset.xlsx
- EDW_extract_Aug2026_C1047_C1122.xlsx
- Client_scorecards_Aug2026_manual.pdf
- TDR_review_log_template.xlsx
