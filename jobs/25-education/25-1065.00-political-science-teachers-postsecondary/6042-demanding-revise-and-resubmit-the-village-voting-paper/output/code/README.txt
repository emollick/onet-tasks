MS-26-0417, revised: code
=========================

Run
    python replicate.py --data PATH_TO_DATA --out PATH_FOR_RESULTS
Python 3.10+ with numpy, pandas, scipy, matplotlib, openpyxl. No internet. Under a minute.
Random steps use a fixed seed (417), so a rerun should match expected_results/ exactly.
Compare results_log.txt with the copy in expected_results/.

What it writes
    results_log.txt     every number in the manuscript, supplement and letter, labelled, with the
                        place each one is used
    results.json        the same numbers, unrounded
    table_*.csv, figure_1_*.csv, figure_1.png, figure_2.png

Input files (not included; the data agreement bars depositing them anywhere)
    community_panel_v3.csv          140 communities x 9 general elections
        community_id, district, year, hub_miles, vap_est, registered, first_site_year, site
        ballots     ELECTION DAY BALLOTS ONLY (the community's precinct row). Early, absentee and
                    question ballots are on district lines. Do not use as total turnout.
        turnout     100 * ballots / registered, so it has the same limit
    voter_history_by_community.csv  registered voters credited with voting, by method
        community_id, district, election_year, voted_election_day, voted_early_in_person,
        voted_absentee_mail, voted_question  (146 communities; six by-mail precincts are dropped)
    site_roster_2015-2022.xlsx      offers of a site, in three rounds, and what became of each
    sovc_district_summary.xlsx      certified district totals, used for checks

Disclosure
    The program stops if a main estimate would rest on fewer than five communities, and withholds
    event-study points that do. Sites opened in 2022 (four) are pooled with 2018. Do not print the
    2018 group alone: 2022 could then be worked out by subtraction. No output holds a community
    code or a community record.
