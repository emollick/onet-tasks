# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Entry\_14\_extraction\_v4.xlsx

[Open the file](output/Entry_14_extraction_v4.xlsx) · Excel workbook, 102 KB

**Sheet: ReadMe**

| Entry 14 extraction workbook, version 4: supervisor safety coaching |   |
|---|---|
| Goes with | Entry 14 v4, March 20, 2026. Replaces the v3 workbook (March 2022). Follows Evidence File Protocol rev. 4. |
| Prepared by | Marisol Haddad, Workforce Research |
| Second check of entries | NOT YET DONE. Name and date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Searches | Main question: to February 28, 2026 (v3 searches to December 31, 2021, plus the March 3, 2026 update). Training without coaching: January 1, 2022 to February 28, 2026 only. |
| Colors | Blue type = typed in from a source. Black = formula or text. Yellow = settings you may change, and key results. |
| SHEETS |   |
| Screening | One decision and one main reason for each of the 75 records in the search export. |
| Flow | Counts by code; order of reasons; items that did not come from the search. |
| Inputs | Clustering settings and protocol thresholds used everywhere. |
| Studies | One row per study: setting, design, risk of bias for each outcome with the reason. |
| Injuries, Climate | One row per study per outcome: raw figures, effect size, standard error, and why our figure differs from the authors'. |
| Recalculations | Quarles base years; Adeyemi SDs; three reports of the rail trial; Ferreira raters; Holm by year. |
| Pool\_Injuries, Pool\_Climate | Main estimates, heterogeneity, leave-one-out, rating by the protocol rules. |
| Pool\_NoCoaching | The same for training without follow-up coaching, pooled apart. |
| Scenarios | The second estimate that protocol section 6 asks for, and every other check quoted in the entry. |
| Bridge\_v3\_v4 | How 0.67 became the new figure, step by step. |
| Company | Injuries a year for our crews; cost; the September pilot; our own trend. |
| Checks | Published figures rebuilt from each paper's own numbers. |
| TO RUN VERSION 5 |   |
| Step 1 | Paste new records under row 76 of Screening and code them. Flow updates to row 400 (update its "Expected" row by hand). |
| Step 2 | Add each new study to Studies. Add its figures to Injuries or Climate: copy a row of the same Basis (COUNTS, MODEL or MEANS) so the formulas come with it. |
| Step 3 | In the Pool sheet, point a "(spare row)" at the new y and SE and change "In?" from 0 to 1. Leave-one-out, rating and Company update themselves. |
| Step 4 | Scenarios and Bridge list their studies by name. Add the new study to the blocks you want to keep: insert a row inside the block, not at its end. |
| Step 5 | Look at Checks. Every line should read OK. |
| OPEN POINTS FOR VERSION 5 |   |
| 1 | The seven v3 papers are in off-site storage. Their figures come from the v3 workbook. Nørgaard was checked against the 2023 report and Devereaux against its corrigendum. The others were not checked again. |
| 2 | Thibodeau &amp; Arsenault 2025 (R075): get the full text. |
| 3 | Training without coaching was never searched for before 2022. Run that search back to the start. |
| 4 | Asante &amp; Morin 2023 (R066): in French, so out under the protocol. Its abstract reports a gain from a two-day course. |

**Sheet: Screening**

| rec\_id | source | accession | authors | year | title | publication | doc\_type | Read at | Code | Linked record or study | Main reason | Other codes that also apply |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R001 | Scopus | 2-s2.0-85030061986 | Yamashita, R.; Ortega, P. | 2024 | Virtual reality hazard training for new scaffolders | Ergonomics in the Field | Journal article | Abstract | X2 |   | Virtual reality hazard training for workers; supervisors took no part. | X4 |
| R002 | Scopus | 2-s2.0-85173640789 | Larkin, P.; Tsosie, M. | 2024 | Total worker health in county road crews: a multi-part intervention | Work, Injury &amp; Prevention | Journal article | Abstract | X2 |   | Combined program: exercise, new tools and health checks started with the supervisor course (2 of 40 hours). |   |
| R003 | PsycINFO | 22-63984-002 | Reinholt, C.; Adler, P. | 2022 | Safety training for front-line supervisors: an umbrella view of practice in 12 firms | Safety Management Today | Trade article | Abstract | X5 |   | Trade article describing practice in 12 firms ("umbrella view" is not a review of studies). | X2, X3 |
| R004 | PsycINFO | 24-99941-009 | Quarles, R.; Dempsey, M.; Yoon, H. | 2024 | Supervisor safety coaching and recordable injuries in a multi-state gas and electric utility: a controlled evaluation | Work, Injury &amp; Prevention | Journal article | Full text | INC | Quarles 2024 | Coached program, concurrent comparison districts, recordables with hours. Authors' figure not used: see Recalculations. |   |
| R005 | Scopus | 2-s2.0-85629152176 | van Aalst, P, Kimura, N. | 2024 | Safety Training For Supervisors And Workplace Injuries: A Meta-Analysis | International Review of Safety Psychology | Journal article | Abstract | DUP | R047 | Same article as R047. |   |
| R006 | PsycINFO | 23-22187-007 | Foss, K.; Delgado, I. | 2023 | Teaching managers about mental health: effects on stigma | Journal of Occupational Behavior and Safety | Journal article | Abstract | X1 |   | Managers in 36 firms, not front-line supervisors of crews; course on mental health stigma. | X2, X4 |
| R007 | PsycINFO | 25-72971-011 | Jamison, K.; Bello, A.; Frost, R. | 2025 | A follow-up survey of coached supervisors: who keeps using it? | Field Operations Research Letters | Journal article | Abstract | X3 |   | Survey of already coached supervisors; no untrained group. | X4 |
| R008 | PsycINFO | 23-32068-009 | Devereaux, P.; Lamontagne, G.; Fitch, R. | 2023 | Corrigendum to "Supervisor safety communication and injuries in municipal public works" (2015) | Work, Injury &amp; Prevention | Correction | Abstract | NOTE | Devereaux 2015 (included since v1-v3) | Corrigendum. Comparison hours should be 1,236,600, not 805,200; rate ratio 0.80 (0.54 to 1.20), not 0.52. Our figure is corrected. |   |
| R009 | PsycINFO | 25-60684-008 | Harcourt, I.; Nwachukwu, C.; Byrne, A.; Tolland, C. | 2025 | Supervisor safety coaching in electricity distribution: a pragmatic cluster-randomised trial in 148 depots | Journal of Occupational Behavior and Safety | Journal article | Full text | INC | Harcourt 2025 | Randomized trial of coaching in electricity distribution; recordables with hours and crew-rated climate at 12 months. |   |
| R010 | PsycINFO | 22-50570-008 | Fontaine, G.; Hurst, M. | 2022 | What supervisors say in job briefings: a conversation analysis of 64 recordings | Applied Crew and Team Research | Journal article | Abstract | X2 |   | Conversation analysis of briefings; no program. | X3, X4 |
| R011 | ProQuest Diss. | 29928650 | Amadi, C. | 2022 | Simulated briefings: testing feedback in a student sample | Doctoral dissertation, Great Lakes State College | Dissertation | Abstract | X1 |   | Business students in an online simulation. | X4 |
| R012 | Scopus | 2-s2.0-85469270901 | Estrada, M, Kowalczyk, J. | 2024 | Online safety communication training for field supervisors: a cluster-randomized trial | Applied Crew and Team Research | Journal article | Abstract | DUP | R020 | Same article as R020. |   |
| R013 | ProQuest Diss. | 29751934 | Voss, E. | 2024 | Safety leadership training transfer: a case study of one shipyard | Doctoral dissertation, Tidewater Graduate Institute | Dissertation | Abstract | X3 |   | Fifteen supervisors interviewed after a course; no comparison group. | X4 |
| R014 | Scopus | 2-s2.0-85639355920 | Quarles, R, Dempsey, M, Yoon, H. | 2024 | Supervisor Safety Coaching And Recordable Injuries In A Multi-State Gas And Electric Utility: A Controlled Evaluation | Work, Injury &amp; Prevention | Journal article | Abstract | DUP | R004 | Same article as R004 (abstract cut short in Scopus). |   |
| R015 | Scopus | 2-s2.0-85887648450 | Ito, M.; Carvalho, J.; Dunn, R. | 2023 | Behaviour-based safety programmes in construction: a systematic review | Ergonomics in the Field | Review | Abstract | X5 |   | Review. Behavior-based safety; supervisor training not assessed on its own. | X2 |
| R016 | PsycINFO | 25-22432-005 | Ferreira, I.; Whitcombe, D.; Nakagawa, K. | 2025 | One day is enough? Safety climate after a single-day course for pipeline supervisors | Field Operations Research Letters | Journal article | Full text | INC | Ferreira 2025 (sub-question) | One-day course without follow-up, randomized. Taken in under the format sub-question only. Crew ratings used, not supervisors' ratings of themselves. |   |
| R017 | PsycINFO | 25-72196-007 | Byrne, A.; Tolland, C. | 2025 | "It gave me permission to stop the job": interviews with supervisors and coaches in a trial of safety coaching | Ergonomics in the Field | Journal article | Abstract | REL | Harcourt 2025 | Interviews with supervisors and coaches from the same trial. No outcome data. | X4 |
| R018 | PsycINFO | 22-40967-008 | Chaudhary, V.; Emmett, L. | 2022 | Text message reminders to supervisors and use of protective equipment | Ergonomics in the Field | Journal article | Abstract | X2 |   | Text message reminders; no training. | X4 |
| R019 | PsycINFO | 24-90657-008 | Campos, D.; Friel, N. | 2024 | Knowledge and attitudes after a safety leadership webinar for construction supervisors | Ergonomics in the Field | Journal article | Abstract | X4 |   | 90-minute webinar; knowledge and attitudes of supervisors on the same day only. Looked at for the format sub-question. |   |
| R020 | PsycINFO | 24-18709-010 | Estrada, M.; Kowalczyk, J. | 2024 | Online safety communication training for field supervisors: a cluster-randomized trial | Applied Crew and Team Research | Journal article | Full text | INC | Estrada 2024 (sub-question) | Three-hour online course without coaching, randomized by crew; crew-rated climate at 6 months. Taken in under the format sub-question only. |   |
| R021 | Scopus | 2-s2.0-85153863931 | Delacroix, M. et al. | 2022 | Safety climate and injury: a cross-sectional study of 2,300 warehouse workers | Journal of Occupational Behavior and Safety | Journal article | Abstract | DUP | R028 | Same article as R028. |   |
| R022 | Scopus | 2-s2.0-85525117963 | Hollis, J. et al. | 2022 | Family-supportive supervisor training and sleep in utility workers | Journal of Occupational Behavior and Safety | Journal article | Abstract | DUP | R073 | Same article as R073. |   |
| R023 | Scopus | 2-s2.0-85755346102 | Eriksen, T.; Vuori, M. | 2025 | A supervisor course on return-to-work conversations: cluster trial | Scandinavian Journal of Work Practice | Journal article | Abstract | X2 |   | Course on return-to-work conversations, not safety communication. | X4 |
| R024 | PsycINFO | 23-44968-010 | Baptiste, O.; Keane, J.; Lowry, H. | 2023 | Under-reporting of injuries in meat processing: comparing company logs with clinic data | Work, Injury &amp; Prevention | Journal article | Abstract | X2 |   | Compares company logs with clinic visits; no program. Read for context on under-reporting. | X3, X4 |
| R025 | Scopus | 2-s2.0-85473955081 | Harcourt I. et al. | 2025 | Supervisor Safety Coaching In Electricity Distribution: A Pragmatic Cluster-Randomised Trial In 148 Depots | Journal of Occupational Behavior and Safety | Journal article | Abstract | DUP | R009 | Same article as R009. |   |
| R026 | Scopus | 2-s2.0-85020514910 | Dietrich, M.; Salo, P. | 2022 | National injury trends in energy distribution, 2005-2020 | Work, Injury &amp; Prevention | Journal article | Abstract | X2 |   | National injury trends; no program. Used as context for our own trend (Company sheet). | X3 |
| R027 | PsycINFO | 23-63174-007 | Pastore, G.; Grünwald, H. | 2023 | Foreman coaching and injury reduction in container terminals: a two-year comparison | International Review of Safety Psychology | Journal article | Full text | X2 | Pastore 2023 (shown in second estimate) | Combined program: a quarterly payment for gangs with no recordable injury began in the coached terminals only, in the first month of follow-up. Effects cannot be separated. |   |
| R028 | PsycINFO | 22-12725-006 | Delacroix, M.; Huang, P.; Stone, V. | 2022 | Safety climate and injury: a cross-sectional study of 2,300 warehouse workers | Journal of Occupational Behavior and Safety | Journal article | Abstract | X2 |   | Cross-sectional survey of warehouse workers; no training. | X3 |
| R029 | Scopus | 2-s2.0-85762060677 | Vance, D.; Ekström, L. | 2022 | How long should a toolbox talk be? | Safety Management Today | Trade article | Abstract | X5 |   | Trade article; no data. | X2 |
| R030 | PsycINFO | 23-84632-006 | Novak, E.; Bright, S.; Chaudhry, A. | 2023 | Supervisor support and return to work after musculoskeletal injury | Work, Injury &amp; Prevention | Journal article | Abstract | X2 |   | Recovery after injury; no program. | X3, X4 |
| R031 | Scopus | 2-s2.0-85505779461 | Abiodun, R.; Lister, F. | 2023 | Charge nurse huddle training and medication errors: a stepped-wedge trial | Hospital Safety and Quality Quarterly | Journal article | Abstract | X1 |   | Charge nurses; health care. | X4 |
| R032 | Scopus | 2-s2.0-85282972413 | Petrov, A.; Simonsen, K. | 2022 | Safety incentives and the reporting of injuries: a vignette study | International Review of Safety Psychology | Journal article | Abstract | X2 |   | Vignette study of bonuses and injury reporting; no training. Read for context on Pastore. | X4 |
| R033 | PsycINFO | 25-56609-005 | Lam, C.; Whitfield, G. | 2025 | Executive safety leadership coaching and board reporting quality | Corporate Governance and Risk Letters | Journal article | Abstract | X1 |   | Chief executives. | X4 |
| R034 | Scopus | 2-s2.0-85569165680 | Novak, E. et al. | 2023 | Supervisor support and return to work after musculoskeletal injury | Work, Injury &amp; Prevention | Journal article | Abstract | DUP | R030 | Same article as R030. |   |
| R035 | PsycINFO | 23-34734-001 | Mallory, T.; Quist, B. | 2023 | Safety coaching in a timber firm: lessons from a pilot | Field Operations Research Letters | Journal article | Abstract | X3 |   | Nine coached supervisors, before and after; no comparison crews. |   |
| R036 | PsycINFO | 23-92367-009 | Bellamy, C.; Rennick, J.; Okonjo, T. | 2023 | Does coaching add to classroom training? Crew safety climate in a three-arm field experiment with track and signal supervisors | Journal of Occupational Behavior and Safety | Journal article | Full text | REL | Rail trial 2022-2025 (R061) | Same 48 railway sections as R061 and R037. Supplies the climate figure for that study (9 months, model allows for work groups). |   |
| R037 | ProQuest Diss. | 29968208 | Okonjo, T. | 2022 | Coaching the foreman: leader communication, crew perceptions and injury in railway maintenance-of-way work | Doctoral dissertation, Lakehead Institute of Technology | Dissertation | Full text | REL | Rail trial 2022-2025 (R061) | Same trial, first report: 3-month climate and 6-month injuries. Replaced by the longer follow-ups in R036 and R061; not counted again. |   |
| R038 | PsycINFO | 23-43564-002 | Pereira, L.; Schmid, U. | 2023 | Transformational leadership and safety behaviour: a daily diary study | Applied Crew and Team Research | Journal article | Abstract | X2 |   | Daily diary study; no training. | X3, X4 |
| R039 | PsycINFO | 24-60842-002 | Roth, N.; Espinoza, T. | 2024 | Safety coaching for teachers of vocational subjects: a controlled study | Journal of Occupational Behavior and Safety | Journal article | Abstract | X1 |   | Vocational teachers and pupils; education. |   |
| R040 | PsycINFO | 24-14558-004 | Adeyemi, F.; Crouch, S. | 2024 | Talking safety on the line: a field study of supervisor coaching in food packaging | Applied Crew and Team Research | Journal article | Full text | INC | Adeyemi 2024 | Coached program, comparison plant, crew-rated climate at 6 months. Printed "SD" is a standard error: see Recalculations. |   |
| R041 | PsycINFO | 23-50953-001 | Holm, M.; Nørgaard, A.; Jespersen, L. | 2023 | Three years on: long-term injury outcomes of supervisor safety-dialogue training in offshore fabrication | Scandinavian Journal of Work Practice | Journal article | Full text | REL | Nørgaard 2019 (included since v2) | Three-year follow-up of the same 64 crews. Comparison crews were trained in months 13 to 17, so only months 1 to 12 are a fair comparison. The 12-month figure is kept. |   |
| R042 | ProQuest Diss. | 28001528 | Hartnell, R. | 2023 | Supervisor humility and crew safety voice in oil and gas | Doctoral dissertation, Gulf Plains University | Dissertation | Abstract | X2 |   | One-time survey of drilling crews; no program. | X3, X4 |
| R043 | PsycINFO | 22-86813-009 | Moreau, S.; Tran, K. | 2022 | Leader walkrounds and patient safety culture on 40 hospital wards | Hospital Safety and Quality Quarterly | Journal article | Abstract | X1 |   | Hospital wards; health care. | X4 |
| R044 | Scopus | 2-s2.0-85303422179 | Iqbal, Z.; Norton, E. | 2022 | Supervisor-focused safety training in garment factories: self-rated outcomes | Journal of Occupational Behavior and Safety | Journal article | Abstract | X4 |   | Two-day course without follow-up; supervisors rated themselves at six weeks; crews not surveyed, no injury data. Looked at for the format sub-question. |   |
| R045 | PsycINFO | 25-78363-006 | Huber, S.; Ansah, K. | 2025 | Foremen as safety coaches: before and after in 12 quarries | Field Operations Research Letters | Journal article | Abstract | X3 |   | All 12 quarries took part; before and after only. |   |
| R046 | Scopus | 2-s2.0-85270083317 | Okafor, N.; Laing, D. | 2025 | Psychological safety and near-miss reporting in air cargo | Applied Crew and Team Research | Journal article | Abstract | X2 |   | Survey study of near-miss reporting; no program. Read for context on near-miss counts. | X3, X4 |
| R047 | PsycINFO | 24-24915-001 | van Aalst, P.; Kimura, N. | 2024 | Safety training for supervisors and workplace injuries: a meta-analysis | International Review of Safety Psychology | Journal article | Full text | X5 |   | Meta-analysis; not pooled. Reference list read (see Flow). Includes Devereaux uncorrected and four before-after studies, so it does not confirm our old figure. |   |
| R048 | Scopus | 2-s2.0-85156982268 | Bellamy, C, Rennick, J, Okonjo, T. | 2023 | Does Coaching Add To Classroom Training? Crew Safety Climate In A Three-Arm Field Experiment With Track And Signal Supervisors | Journal of Occupational Behavior and Safety | Journal article | Abstract | DUP | R036 | Same article as R036. |   |
| R049 | PsycINFO | 23-36088-001 | Silva, R.; Nyman, O. | 2023 | Measuring group-level safety climate: a short form in six languages | International Review of Safety Psychology | Journal article | Abstract | X2 |   | Scale development; no program. | X3 |
| R050 | PsycINFO | 23-40151-005 | Ellery, S.; Mwangi, P. | 2023 | Language barriers between supervisors and crews in hotel housekeeping | Applied Crew and Team Research | Journal article | Abstract | X1 |   | Hotel housekeeping; not an industrial, field, transport or construction crew. | X2, X4 |
| R051 | PsycINFO | 22-75623-005 | Wexler, A.; Nandi, S. | 2022 | Supervisor training, new guardrails and a job rotation scheme in a bottling plant | Field Operations Research Letters | Journal article | Abstract | X2 |   | Combined program: guardrails and job rotation began in the same quarter. |   |
| R052 | Scopus | 2-s2.0-85195852307 | McBride, S.; Oh, J. | 2025 | Wearable sensors and supervisor feedback on lifting in parcel depots | Ergonomics in the Field | Journal article | Abstract | X2 |   | Lifting sensors with feedback; supervisors not trained in communication. | X4 |
| R053 | PsycINFO | 24-42584-004 | Kessler, D.; Amundsen, I. | 2024 | Peer-to-peer safety observation in refinery crews: an interrupted time series | Work, Injury &amp; Prevention | Journal article | Abstract | X2 |   | Peer observation cards; supervisors had no role. | X3 |
| R054 | Scopus | 2-s2.0-85648461144 | Holm, M, Nørgaard, A, Jespersen, L. | 2023 | Three years on: long-term injury outcomes of supervisor safety-dialogue training in offshore fabrication | Scandinavian Journal of Work Practice | Journal article | Abstract | DUP | R041 | Same article as R041. |   |
| R055 | Scopus | 2-s2.0-85730278478 | Lindgren, F.; Aalto, S. | 2025 | Cost and cost-effectiveness of supervisor training in Nordic paper mills | Scandinavian Journal of Work Practice | Journal article | Abstract | X4 |   | Cost study; injury effects taken from earlier papers and not measured again. | X3 |
| R056 | Scopus | 2-s2.0-85984770515 | Gallagher, N.; Roux, E. | 2022 | Training workers to speak up about hazards: a randomised trial among apprentices | Ergonomics in the Field | Journal article | Abstract | X1 |   | Apprentices in classes; supervisors not part of the program. | X2, X4 |
| R057 | PsycINFO | 24-53518-005 | Osei, B.; Marchand, T. | 2024 | Does safety climate predict injury or does injury predict climate? A four-wave panel study | International Review of Safety Psychology | Journal article | Abstract | X2 |   | Panel study; no program. Read for context: climate is a weak guide to later injuries. | X3 |
| R058 | PsycINFO | 24-58330-001 | Anand, R.; Theriault, P. | 2024 | Supervisor incivility and crew safety silence | Applied Crew and Team Research | Journal article | Abstract | X2 |   | Survey study of incivility; no training. | X3, X4 |
| R059 | Scopus | 2-s2.0-85602490901 | Harcourt, I.; Nwachukwu, C. | 2023 | Coaching for safety in power distribution: first-year findings | Proceedings of the European Forum on Safety at Work | Conference abstract | Abstract | REL | Harcourt 2025 | Conference abstract with first-year results of the same trial; replaced by the full 24-month report. | X5 |

… (16 more rows in the original file)

**Sheet: Flow**

| Counts from the Screening sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| Code | Meaning | PsycINFO | Scopus | ProQuest Diss. | Total |
| INC | Included | 6 | 0 | 0 | 6 |
| REL | Second or later report of an included study | 3 | 2 | 1 | 6 |
| DUP | Duplicate record | 0 | 10 | 0 | 10 |
| AWT | Eligible on abstract, full text not obtained | 0 | 1 | 0 | 1 |
| X1 | Wrong population | 5 | 3 | 1 | 9 |
| X2 | Wrong or combined intervention, or none | 16 | 8 | 1 | 25 |
| X3 | No comparison group | 4 | 0 | 1 | 5 |
| X4 | No eligible outcome | 1 | 2 | 0 | 3 |
| X5 | Report type | 5 | 3 | 0 | 8 |
| X6 | Not in English | 0 | 1 | 0 | 1 |
| NOTE | Bears on an included study | 1 | 0 | 0 | 1 |
| Total |   | 41 | 30 | 4 | 75 |
| Expected | Counts in the library's handover note, March 4, 2026 | 41 | 30 | 4 | 75 |
| Match? |   | OK | OK | OK | OK |
| Order used to choose the one main reason |   |   |   |   |   |
| 1. DUP. The copy kept is the one the library supplied in full, or else the one with the full author list. |   |   |   |   |   |
| 2. REL or NOTE, so that every report stays tied to its study, even where X5 would also apply (R059, R060). |   |   |   |   |   |
| 3. X5, then X6, then X1, X2, X3, X4: the first that applies is the main reason. Others are listed in the last column of Screening. |   |   |   |   |   |
| 4. INC or AWT. |   |   |   |   |   |
| Programs without follow-up coaching would be X2 on the main question. They are INC under the format sub-question (protocol section 3) because management asked about online training. |   |   |   |   |   |
| Items that did not come from the search export |   |   |   |   |   |
| Item | What it is | Decision |   |   |   |
| Vendor brief | CrewLead Systems, SafeTalk Online, CO-2025-04 (packet C, item 5). Sales material: three clients picked from those that launched after a rise in incidents, year before and year after, figures supplied by clients. | X5 |   |   |   |
| Petrie 2012 | Named in van Aalst &amp; Kimura (R047), Table 1. Before-after. | X3 |   |   |   |
| Sokolov 2016 | As above. Before-after. | X3 |   |   |   |
| Aldana &amp; Reyes 2018 | As above. Before-after. | X3 |   |   |   |
| Mbatha 2021 | As above. Before-after. | X3 |   |   |   |
| v3 studies | Seven studies carried forward from v3. Figures taken from the v3 workbook; the papers are in off-site storage and were not read again. | INC |   |   |   |
| Studies behind each estimate |   |   |   |   |   |
|   | Main question, injuries | 7 |   |   |   |
|   | Main question, climate | 9 |   |   |   |
|   | Main question, studies in all (7 from v3 and 4 new: Rail trial, Harcourt, Quarles, Adeyemi) | 11 |   |   |   |
|   | Sub-question, climate (Ferreira, Estrada, classroom-only arm of Rail trial) | 3 |   |   |   |
|   | Sub-question, injuries (Ferreira, classroom-only arm of Rail trial) | 2 |   |   |   |

**Sheet: Inputs**

| Settings used across the workbook |   |   |
|---|---|---|
| Blue cells are typed in. Change a setting here and everything recalculates. |   |   |
| Setting | Value | Where it comes from |
| Normal multiplier for 95% intervals | 1.96 | As in v3. |
| Variance inflation for injury counts (group clustering) | 1.9 | Applies to studies that gave only counts. Injuries bunch in some crews, so the simple count formula gives intervals that are too narrow. Derived below. |
| Intraclass correlation for crew climate | 0.1 | Applies to studies that gave only individual means and SDs. Midway between .09 (Harcourt, crew level) and .12 (Bellamy, work group). |
| Injury benefit that would matter (rate ratio) | 0.9 | Protocol section 8: a fall of 10 percent or more. |
| Climate benefit that would matter (g) | 0.2 | Protocol section 8. |
| Minimum studies for Established | 4 | Protocol section 8. |
| Minimum studies for Not supported | 3 | Protocol section 8. |
| How the variance inflation was derived |   |   |
| Trial that reports it | Ratio of variances | Working |
| Nørgaard 2019, 12 months (reported in Holm 2023) | 1.3611 | Standard error 0.21 with crew effect, 0.18 without. |
| Rail trial, 24 months (Sundaram 2025) | 1.8717 | Standard error 0.223 with section effect, 0.163 without. |
| Harcourt 2025, 24 months | 1.9 | Stated in the paper: variance 1.9 times that of a Poisson model. |
| Why 1.9 and not 1.4 |   | The four main-question studies that gave only counts followed injuries for 18 to 24 months. Both 24-month trials give about 1.9. Bunching grows with follow-up time. Scenarios shows the result at 1.0 (no correction, as in v3) and 1.4. |

**Sheet: Studies**

| Study | Reports used | Country | Sector | Design | Unit | Units (program / comparison) | Field contacts per supervisor | Follow-up, months (climate / injuries) | Risk of bias: injuries | Reason | Risk of bias: climate | Reason | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lindqvist 2008 | Lindqvist, Aho &amp; Tamm 2008 | Finland, Sweden | Paper mills | Comparison group | Supervisor and crew | 18 / 18 | 4 | 6 / 24 | Moderate | Rating carried from v3; paper not read again. Not randomized; injury rates alike in the two years before. | Moderate | Rating carried from v3; paper not read again. Not randomized; crews knew their supervisor was coached. | Two mills each side, so mill and program cannot be fully told apart. Crew-level clustering correction may be too small. |
| Brannigan 2011 | Brannigan &amp; Oyelaran 2011 | US | Electrical contractor | Randomized | Crew | 14 / 14 | 6 | 6 / 24 | Low | Rating carried from v3; paper not read again. Randomized; everyone who worked in the crews was followed. | Low | Rating carried from v3; paper not read again. Randomized; survey on one day. |   |
| Castellanos 2013 | Castellanos, Reuter &amp; Pike 2013 | US | Meat processing | Comparison group | Crew | 8 / 8 | 5 | 4 / - | - | Injuries not reported by group. | Moderate | Rating carried from v3; paper not read again. Not randomized; one plant, two shifts. |   |
| Devereaux 2015 | Devereaux, Lamontagne &amp; Fitch 2015; corrigendum 2023 (R008) | Canada | Municipal public works | Comparison group | Department | 15 / 15 | 3 | - / 18 | Moderate | Not randomized; departments matched, rates alike in the three years before. Hours error now corrected by the authors. | - | Measured but not reported by group. | Corrected figure used from v4. |
| Hsieh 2017 | Hsieh &amp; Marchetti 2017 | US | Steel service centers | Randomized | Crew | 20 / 20 | 6 | 9 / - | - | Injuries not reported. | Low | Rating carried from v3; paper not read again. Randomized; model allows for crews. |   |
| Nørgaard 2019 | Nørgaard, Kjær &amp; Holm 2019; Holm et al. 2023 (R041) | Denmark | Offshore fabrication | Randomized | Crew | 32 / 32 | 6 | 12 / 12 | Low | Randomized; register data coded blind; complete follow-up. Holds for months 1 to 12 only. | Low | Rating carried from v3; paper not read again. Randomized; model allows for crews. | Comparison crews were trained in months 13 to 17, so years two and three compare trained crews with trained crews. |
| Tran-Whitlock 2020 | Tran-Whitlock 2020 (dissertation) | US | Water utility | Comparison group | Crew | 6 / 6 | 3 | 6 / - | - | Injuries too few to analyze. | Moderate | Rating carried from v3; paper not read again. Not randomized; 12 crews. |   |
| Rail trial 2022-2025 | Sundaram &amp; Rennick 2025 (R061, injuries); Bellamy et al. 2023 (R036, climate); Okonjo 2022 (R037, first report) | North America | Freight railway track crews | Randomized, three arms | Section | 16 / 16 (and 16 classroom only) | 8 | 9 / 24 | Low | Randomized; every employee followed; injuries from returns audited by the regulator. | Moderate | Randomized, but 35 percent did not complete both surveys and crews saw the coach. | One trial, three reports. See Recalculations for how they were matched. |
| Harcourt 2025 | Harcourt et al. 2025 (R009); protocol R060; abstract R059; interviews R017 | UK, Ireland, Australia | Electricity distribution | Randomized | Depot | 74 / 74 | 6 | 12 / 24 | Low | Randomized; plan lodged in advance; coders blind; no depot lost. Coaching raised reporting, which could hide some benefit. | Low | Randomized; 74 percent replied; model allows for depots. | Largest trial. "Recordable" here includes some first-aid cases. |
| Quarles 2024 | Quarles, Dempsey &amp; Yoon 2024 (R004) | US | Gas and electric utility | Comparison group | District | 11 / 11 | 6 | - / 24 | Moderate | As recalculated here from 2017-2019: not randomized, but groups alike in those years. As published: HIGH, because districts were picked for their worst year and then compared with that year. | - | Climate not measured. | Authors' figure (0.54) appears only in the second estimate. |
| Adeyemi 2024 | Adeyemi &amp; Crouch 2024 (R040) | UK | Food packaging | Comparison group | Plant (7 crews each) | 7 / 7 | 10 | 6 / - | - | Seven injuries in all; not analyzed. | Moderate | Not randomized; one plant each side; climate alike before the course. | Plant and program cannot be fully told apart. |
| Ferreira 2025 (sub-question) | Ferreira, Whitcombe &amp; Nakagawa 2025 (R016) | Canada | Pipeline maintenance | Randomized | Supervisor and crew | 22 / 22 | 0 | 6 / 18 | Low | Randomized; company log; none lost. Few injuries. | Low | Randomized; 91 percent of crew members replied. Rating is for crew ratings; supervisors' ratings of themselves would be high. | One-day classroom course, no follow-up. |
| Estrada 2024 (sub-question) | Estrada &amp; Kowalczyk 2024 (R020) | US | Telecom and water services | Randomized | Crew | 31 / 31 | 0 | 6 / - | - | Injuries not collected. | Low | Randomized; model allows for crews. | Three-hour online course, no follow-up. The only study of the format proposed. |
| Pastore 2023 (not included) | Pastore &amp; Grünwald 2023 (R027) | Italy and others | Container terminals | Comparison group | Terminal | 4 / 4 | 10 | - / 12 | High | Excluded as X2. Bonus for no recordables in coached terminals only; foremen classify injuries; days-away cases and clinic visits did not fall. | - |   | Shown in the second estimate only. |
| Thibodeau 2025 (awaited) | Thibodeau &amp; Arsenault 2025 (R075) | Canada | Sawmills | Randomized | Crew | 22 crews | 6 | - / 12 | Not rated | Full text not obtained. | - | Not measured. | Abstract figure shown as a what-if in Scenarios. |

**Sheet: Injuries**

| Injury data, one row per study |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = taken from a paper. "Basis" decides how the standard error is worked out: COUNTS = from injuries, times variance inflation; MODEL = from the authors' interval. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Program injuries | Program hours | Comparison injuries | Comparison hours | Source in paper | Basis | Reported RR | Reported low | Reported high | Rate ratio used | log RR | SE used | How the figure was obtained | Authors' first figure | Why ours differs, if it does |
| Lindqvist 2008 | 45 | 1196000 | 64 | 1222000 | Table 3 (v3 workbook) | COUNTS |   |   |   | 0.7184 | -0.3307 | 0.2682 | From counts; interval widened for clustering | 0.72 (from counts) | Same estimate as v3; wider interval. |
| Brannigan 2011 | 20 | 642000 | 29 | 663000 | Table 5 (v3 workbook) | COUNTS |   |   |   | 0.7122 | -0.3394 | 0.4006 | From counts; interval widened for clustering | 0.71 (from counts) | Same estimate as v3; wider interval. |
| Devereaux 2015 | 43 | 1180800 | 56 | 1236600 | Table 4 as corrected 2023 (R008) | COUNTS |   |   |   | 0.8041 | -0.218 | 0.2795 | From counts with corrected hours; interval widened for clustering | 0.52; corrected to 0.80 | v3 used 805,200 comparison hours, which left out seasonal employees. Authors corrected this in 2023. |
| Nørgaard 2019 | 58 | 1760000 | 73 | 1742000 | Table 2 and text | MODEL | 0.79 | 0.52 | 1.2 | 0.79 | -0.2357 | 0.2133 | Authors' model with crew effect, months 1-12 | 0.79; 0.90 in the 2023 report | The 2023 report leads with months 1-36. Comparison crews were trained from month 13, so later months are not a test of the program. |
| Rail trial 2022-2025 | 71 | 2391000 | 79 | 2396000 | Sundaram Table 2 | MODEL | 0.9 | 0.58 | 1.39 | 0.9 | -0.1054 | 0.223 | Authors' model with section effect, 24 months, coached v no training | 0.90 | Used as given. The 0.69 at 6 months (Okonjo) is the same trial with 42 injuries and is not counted again. |
| Harcourt 2025 | 378 | 21600000 | 391 | 21200000 | Table 2 | MODEL | 0.95 | 0.78 | 1.16 | 0.95 | -0.0513 | 0.1012 | Authors' model with depot effect, 24 months | 0.95 | Used as given. |
| Quarles 2024 |   |   |   |   | Table 1, recalculated | RECALC |   |   |   | 1.0061 | 0.0061 | 0.1995 | Change from 2017-2019 to 2021-2022, program over comparison; interval widened for clustering | 0.54 | Districts were chosen for a bad 2020 and then compared with 2020. See Recalculations. |
| Sub-question: training without follow-up coaching |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Program injuries | Program hours | Comparison injuries | Comparison hours | Source in paper | Basis | Reported RR | Reported low | Reported high | Rate ratio used | log RR | SE used | How the figure was obtained | Authors' first figure | Why ours differs, if it does |
| Rail trial, classroom-only arm | 81 | 2404000 | 79 | 2396000 | Sundaram Table 2 | MODEL | 1.02 | 0.67 | 1.55 | 1.02 | 0.0198 | 0.214 | Authors' model with section effect, 24 months | 1.02 | Used as given. Same untrained group as the coached arm, so the two are never pooled together. |
| Ferreira 2025 | 16 | 560000 | 17 | 575000 | Results text | COUNTS |   |   |   | 0.9664 | -0.0342 | 0.4801 | From counts; interval widened for clustering | 0.97 (0.49 to 1.91) | Same estimate; wider interval. |
| Published figures used only in the second estimate or what-ifs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Program injuries | Program hours | Comparison injuries | Comparison hours | Source in paper | Basis | Reported RR | Reported low | Reported high | Rate ratio used | log RR | SE used | How the figure was obtained | Authors' first figure | Why ours differs, if it does |
| Quarles 2024, as published |   |   |   |   | Abstract, Table 1 text | MODEL | 0.54 | 0.38 | 0.77 | 0.54 | -0.6162 | 0.1802 | Authors' figure; base year 2020 | 0.54 | High risk of bias. |
| Pastore 2023, as published | 44 | 1440000 | 71 | 1416000 | Table 3 | MODEL | 0.61 | 0.42 | 0.89 | 0.61 | -0.4943 | 0.1916 | Authors' figure | 0.61 | Excluded X2; bonus scheme. |
| Thibodeau 2025, abstract only |   |   |   |   | Abstract | MODEL | 0.78 | 0.41 | 1.48 | 0.78 | -0.2485 | 0.3275 | Abstract | 0.78 | Awaited. |
| Nørgaard/Holm, months 1-36 | 165 | 5243000 | 182 | 5191000 | Holm Table 2 | MODEL | 0.9 | 0.7 | 1.16 | 0.9 | -0.1054 | 0.1289 | Authors' figure over three years | 0.90 | Comparison crews trained from month 13. |
| Devereaux 2015, as printed in 2015 | 43 | 1180800 | 56 | 805200 | Table 4 before correction | COUNTS |   |   |   | 0.5236 | -0.647 | 0.2795 | Superseded. Kept for the v3-to-v4 bridge. | 0.52 | Withdrawn by the authors. |
| Quarles 2024, 2021-2022 rates only | 151 | 9230000 | 167 | 10040000 | Table 1 | COUNTS |   |   |   | 0.9835 | -0.0166 | 0.1548 | Program years only, no base period | - | Second way to take 2020 out. |
| Injury severity and reporting (described, not pooled) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Outcome |   | Rate ratio | 95% CI | Reading |   |   |   |   |   |   |   |   |   |   |
| Harcourt 2025 | Seven or more days away |   | 0.79 | 0.56 to 1.11 | Fewer, but could be chance; not the main outcome |   |   |   |   |   |   |   |   |   |   |
| Harcourt 2025 | First aid or medical treatment only |   | 1 | 0.81 to 1.24 | No difference |   |   |   |   |   |   |   |   |   |   |
| Harcourt 2025 | Near-miss reports |   | 1.62 | 1.31 to 2.00 | More reporting under coaching; seriousness the same |   |   |   |   |   |   |   |   |   |   |
| Rail trial 2022-2025 | Days-away injuries |   | 22 v 28 |   | Coached v no training; few cases |   |   |   |   |   |   |   |   |   |   |
| Pastore 2023 | Days away / clinic visits |   | 1.03 / 1.03 | 0.57 to 1.84 / 0.81 to 1.30 | No fall where the foreman's entry does not matter |   |   |   |   |   |   |   |   |   |   |
| Pastore 2023 | Near-miss reports |   | 0.62 | 0.52 to 0.73 | Less reporting under a bonus |   |   |   |   |   |   |   |   |   |   |

**Sheet: Climate**

| Crew-rated safety climate, one row per study |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MEANS = g from means and SDs, variance times design effect 1 + (crew members per crew - 1) x intraclass correlation. MODEL = authors' model estimate and interval. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Program mean | Program SD | Program n | Comp. mean | Comp. SD | Comp. n | Crews | Months | Basis | Reported SMD | Reported low | Reported high | Design effect | g used | SE used |
| Lindqvist 2008 | 3.78 | 0.71 | 210 | 3.47 | 0.7 | 205 | 36 | 6 | MEANS |   |   |   | 2.0528 | 0.4389 | 0.1415 |
| Brannigan 2011 | 3.91 | 0.66 | 122 | 3.65 | 0.68 | 118 | 28 | 6 | MEANS |   |   |   | 1.7571 | 0.3869 | 0.1721 |
| Castellanos 2013 | 3.62 | 0.74 | 96 | 3.24 | 0.72 | 92 | 16 | 4 | MEANS |   |   |   | 2.075 | 0.5182 | 0.2119 |
| Hsieh 2017 |   |   |   |   |   |   | 40 | 9 | MODEL | 0.31 | 0.1 | 0.52 | - | 0.31 | 0.1071 |
| Nørgaard 2019 |   |   |   |   |   |   | 64 | 12 | MODEL | 0.36 | 0.12 | 0.6 | - | 0.36 | 0.1224 |
| Tran-Whitlock 2020 | 3.88 | 0.64 | 58 | 3.5 | 0.66 | 55 | 12 | 6 | MEANS |   |   |   | 1.8417 | 0.5808 | 0.2583 |
| Rail trial 2022-2025 |   |   |   |   |   |   | 32 | 9 | MODEL | 0.34 | 0.07 | 0.61 | - | 0.34 | 0.1378 |
| Harcourt 2025 | 3.86 |   |   | 3.67 |   |   | 148 | 12 | MODEL | 0.27 | 0.13 | 0.41 | - | 0.27 | 0.0714 |
| Adeyemi 2024 | 3.94 | 0.72 | 64 | 3.66 | 0.7029 | 61 | 14 | 6 | MEANS |   |   |   | 1.7929 | 0.391 | 0.2409 |
| Sub-question: training without follow-up coaching |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Program mean | Program SD | Program n | Comp. mean | Comp. SD | Comp. n | Crews | Months | Basis | Reported SMD | Reported low | Reported high | Design effect | g used | SE used |
| Rail trial, classroom-only arm |   |   |   |   |   |   | 32 | 9 | MODEL | 0.07 | -0.2 | 0.34 | - | 0.07 | 0.1378 |
| Ferreira 2025 | 3.71 | 0.73 | 188 | 3.67 | 0.71 | 179 | 44 | 6 | MEANS |   |   |   | 1.7341 | 0.0554 | 0.1375 |
| Estrada 2024 | 3.66 |   |   | 3.64 |   |   | 62 | 6 | MODEL | 0.03 | -0.13 | 0.19 | - | 0.03 | 0.0816 |

… (more columns in the original file)

**Sheet: Recalculations**

| Recalculations and published figures that were not used as printed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A. Quarles 2024: base period 2017-2019 in place of 2020 |   |   |   |   |   |   |
| Year | Program injuries | Program hours (m) | Comparison injuries | Comparison hours (m) |   | Note |
| 2017 | 76 | 4.58 | 84 | 4.96 |   | In November 2020 the districts were ranked on their 2020 rate and the worst eleven went first. A group picked for its worst year tends to fall back the next year whatever is done. |
| 2018 | 79 | 4.6 | 81 | 4.98 |   |   |
| 2019 | 73 | 4.62 | 88 | 5.03 |   |   |
| 2020 | 126 | 4.61 | 75 | 5.01 |   | 2020: program districts jump to 126, about 50 above each of the three years before. Comparison districts do not. |
| 2021 | 77 | 4.61 | 85 | 5.01 |   |   |
| 2022 | 74 | 4.62 | 82 | 5.03 |   |   |
| Rates per 200,000 hours | Program | Comparison | Program / comparison |   |   |   |
| 2017-2019 | 3.3043 | 3.3801 | 0.9776 |   |   |   |
| 2020 | 5.4664 | 2.994 | 1.8258 |   |   |   |
| 2021-2022 | 3.2719 | 3.3267 | 0.9835 |   |   |   |
| Authors' figure rebuilt: change from 2020 | 0.5387 |   |   |   |   | Matches the published 0.54. |
| Program years only, no base | 0.9835 |   |   |   |   |   |
| FIGURE USED: change from 2017-2019 | 1.0061 |   |   |   |   | Keeps the authors' design (change in one group over change in the other). Only the base years differ. 2020 is left out because it was used to pick the districts. |
| SE before clustering | 0.1447 |   |   |   |   |   |
| SE used | 0.1995 |   |   |   |   |   |
| 95% interval | 0.6805 | 1.4875 |   |   |   |   |
| B. Adeyemi 2024: standard errors printed as SDs |   |   |   |   |   |   |
| Item | Coached | Comparison |   |   |   | Note |
| Printed "SD", full scale | 0.09 | 0.09 |   |   |   | Scores ran from below 2 to 5, and 41 and 28 percent of members scored 4.25 or more. Neither is possible with an SD of 0.09. |
| Respondents | 64 | 61 |   |   |   |   |
| SD, coached = printed value x square root of n | 0.72 |   |   |   |   |   |
| SD, comparison = printed value x square root of n | 0.7029 |   |   |   |   |   |
| g from these SDs | 0.391 |   |   |   |   |   |
| Check: d from F(1,122) = 4.84 | 0.3937 |   |   |   |   | Agrees, so the reading as standard errors is right. |
| d if 0.09 were a true SD | 3.1111 |   |   |   |   | Not believable. |
| C. Rail trial: why three reports are counted as one study |   |   |   |   |   |   |
| Feature | Okonjo 2022 | Bellamy 2023 | Sundaram 2025 |   |   | Note |
| Sections / groups | 48 | 48 | 48 |   |   | Three arms of 16 in each. |
| Arms | coached, classroom, none | training + coaching, training, none | with, without coaching, none |   |   |   |
| Start | April-May 2019 | spring 2019 | 1 April 2019 |   |   |   |
| Field visits | 8, fortnightly | 8, every two weeks | 8 over sixteen weeks |   |   |   |
| Employees on roster | 1902 | 1,868 eligible | 1902 |   |   |   |
| Coached hours | 611000 | - | 2391000 |   |   | 6 months against 24: four times as many. |
| People | T. Okonjo | Bellamy, Rennick, Okonjo | Sundaram, Rennick; thanks Bellamy |   |   | Okonjo says injury data will go on being supplied; Sundaram says survey results are reported elsewhere. |
| D. Ferreira 2025: whose ratings |   |   |   |   |   |   |
| Supervisors rating their own crews, d | 0.5792 |   |   |   |   | Authors' headline, 0.58. Not an eligible outcome. |
| Crew members, g (used) | 0.0554 |   |   |   |   |   |
| E. Holm 2023: by year |   |   |   |   |   |   |
| Period | Program injuries | Program hours | Comparison injuries | Comparison hours | Rate ratio | Note |
| Months 1-12 | 58 | 1760000 | 73 | 1742000 | 0.7864 | Comparison crews untrained: fair test. |
| Months 13-24 | 55 | 1752000 | 56 | 1731000 | 0.9704 | Comparison crews took the workshops in months 13-14 and finished observed shifts by month 17. |
| Months 25-36 | 52 | 1731000 | 53 | 1718000 | 0.9738 | Both groups trained. |
| Comparison rate per 200,000 h: year 1, 2, 3 | 8.3812 | 6.4702 | 6.17 |   |   | The gap closed because the comparison crews came down after training, not because program crews went back up. This is not evidence that the effect wears off. |

**Sheet: Pool\_Injuries**

| Recordable injuries: main estimate, coached programs v no training |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DerSimonian-Laird random effects, as protocol section 7. Set "In?" to 0 to take a study out. New study: fill a spare row and set it to 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Main estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | In? (1/0) | Estimate (y) | SE | Variance | w (fixed) | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) | Weight % | Effect | 95% low | 95% high | Leave-one-out: tau^2 |
| Lindqvist 2008 | 1 | -0.3307 | 0.2682 | 0.0719 | 13.9063 | -4.599 | 1.521 | 193.386 | 13.9063 | -4.599 | 0.0703 | 0.7184 | 0.4247 | 1.2152 | 0 |
| Brannigan 2011 | 1 | -0.3394 | 0.4006 | 0.1605 | 6.2299 | -2.1143 | 0.7175 | 38.8112 | 6.2299 | -2.1143 | 0.0315 | 0.7122 | 0.3248 | 1.5619 | 0 |
| Devereaux 2015 | 1 | -0.218 | 0.2795 | 0.0781 | 12.8017 | -2.7905 | 0.6083 | 163.884 | 12.8017 | -2.7905 | 0.0648 | 0.8041 | 0.465 | 1.3907 | 0 |
| Nørgaard 2019 | 1 | -0.2357 | 0.2133 | 0.0455 | 21.9736 | -5.1797 | 1.221 | 482.841 | 21.9736 | -5.1797 | 0.1111 | 0.79 | 0.52 | 1.2001 | 0 |
| Rail trial 2022-2025 | 1 | -0.1054 | 0.223 | 0.0497 | 20.1149 | -2.1193 | 0.2233 | 404.61 | 20.1149 | -2.1193 | 0.1017 | 0.9 | 0.5814 | 1.3933 | 0 |
| Harcourt 2025 | 1 | -0.0513 | 0.1012 | 0.0103 | 97.5553 | -5.0039 | 0.2567 | 9517.03 | 97.5553 | -5.0039 | 0.4934 | 0.95 | 0.779 | 1.1585 | 0 |
| Quarles 2024 | 1 | 0.0061 | 0.1995 | 0.0398 | 25.1236 | 0.1525 | 0.0009 | 631.194 | 25.1236 | 0.1525 | 0.1271 | 1.0061 | 0.6805 | 1.4875 | 0 |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Studies (k) | 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Q | 2.1769 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tau squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| I squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled y | -0.1095 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SE | 0.0711 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POOLED ESTIMATE (rate ratio) | 0.8963 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | 0.7796 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 1.0303 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Excludes no effect with any one study left out? | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RATING (protocol section 8) | Unsettled |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: SE with t distribution (never below DL) | 0.0711 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | 0.7531 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 1.0666 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, low | 0.8071 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, high | 0.9953 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The check without the floor gives a narrower interval than the standard model, because these studies agree with each other more closely than chance would predict (Q is below its degrees of freedom). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| That is a known weakness of the method with few studies, so the floored version is the one to read. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pool\_Climate**

| Crew-rated safety climate: main estimate, coached programs v no training |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Main estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | In? (1/0) | Estimate (y) | SE | Variance | w (fixed) | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) | Weight % | Effect | 95% low | 95% high | Leave-one-out: tau^2 |
| Lindqvist 2008 | 1 | 0.4389 | 0.1415 | 0.02 | 49.9482 | 21.9207 | 9.6203 | 2494.82 | 49.9482 | 21.9207 | 0.0924 | 0.4389 | 0.1615 | 0.7162 | 0 |
| Brannigan 2011 | 1 | 0.3869 | 0.1721 | 0.0296 | 33.7773 | 13.0681 | 5.0559 | 1140.91 | 33.7773 | 13.0681 | 0.0625 | 0.3869 | 0.0496 | 0.7241 | 0 |
| Castellanos 2013 | 1 | 0.5182 | 0.2119 | 0.0449 | 22.28 | 11.5465 | 5.9839 | 496.4 | 22.28 | 11.5465 | 0.0412 | 0.5182 | 0.103 | 0.9335 | 0 |
| Hsieh 2017 | 1 | 0.31 | 0.1071 | 0.0115 | 87.1111 | 27.0044 | 8.3714 | 7588.35 | 87.1111 | 27.0044 | 0.1611 | 0.31 | 0.1 | 0.52 | 0 |
| Nørgaard 2019 | 1 | 0.36 | 0.1224 | 0.015 | 66.6944 | 24.01 | 8.6436 | 4448.15 | 66.6944 | 24.01 | 0.1233 | 0.36 | 0.12 | 0.6 | 0 |
| Tran-Whitlock 2020 | 1 | 0.5808 | 0.2583 | 0.0667 | 14.9857 | 8.7041 | 5.0556 | 224.57 | 14.9857 | 8.7041 | 0.0277 | 0.5808 | 0.0745 | 1.0871 | 0 |
| Rail trial 2022-2025 | 1 | 0.34 | 0.1378 | 0.019 | 52.6968 | 17.9169 | 6.0918 | 2776.96 | 52.6968 | 17.9169 | 0.0975 | 0.34 | 0.07 | 0.61 | 0 |
| Harcourt 2025 | 1 | 0.27 | 0.0714 | 0.0051 | 196 | 52.92 | 14.2884 | 38416 | 196 | 52.92 | 0.3625 | 0.27 | 0.13 | 0.41 | 0 |
| Adeyemi 2024 | 1 | 0.391 | 0.2409 | 0.058 | 17.2366 | 6.7397 | 2.6353 | 297.101 | 17.2366 | 6.7397 | 0.0319 | 0.391 | -0.0811 | 0.8631 | 0 |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Studies (k) | 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Q | 3.2498 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tau squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| I squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled y | 0.34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SE | 0.043 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POOLED ESTIMATE (g) | 0.34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | 0.2557 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 0.4243 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Excludes no effect with any one study left out? | yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RATING (protocol section 8) | Established |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: SE with t distribution (never below DL) | 0.043 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | 0.2408 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 0.4391 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, low | 0.2768 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, high | 0.4032 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pool\_NoCoaching**

| Format sub-question: supervisor training WITHOUT follow-up coaching v no training |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled apart from the main question (protocol section 3). The search for this covers January 2022 to February 2026 only; v1 to v3 did not search for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crew-rated safety climate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | In? (1/0) | Estimate (y) | SE | Variance | w (fixed) | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) | Weight % | Effect | 95% low | 95% high | Leave-one-out: tau^2 |
| Rail trial, classroom-only arm | 1 | 0.07 | 0.1378 | 0.019 | 52.6968 | 3.6888 | 0.2582 | 2776.96 | 52.6968 | 3.6888 | 0.2061 | 0.07 | -0.2 | 0.34 | 0 |
| Ferreira 2025 | 1 | 0.0554 | 0.1375 | 0.0189 | 52.8661 | 2.9297 | 0.1624 | 2794.82 | 52.8661 | 2.9297 | 0.2068 | 0.0554 | -0.2142 | 0.325 | 0 |
| Estrada 2024 | 1 | 0.03 | 0.0816 | 0.0067 | 150.062 | 4.5019 | 0.1351 | 22518.8 | 150.062 | 4.5019 | 0.587 | 0.03 | -0.13 | 0.19 | 0 |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Studies (k) | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Q | 0.0719 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tau squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| I squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled y | 0.0435 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SE | 0.0625 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POOLED ESTIMATE (g) | 0.0435 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | -0.0791 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 0.1661 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Excludes no effect with any one study left out? | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RATING (protocol section 8) | Not supported |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: SE with t distribution (never below DL) | 0.0625 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | -0.2256 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 0.3126 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, low | -0.0075 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, high | 0.0945 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recordable injuries |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | In? (1/0) | Estimate (y) | SE | Variance | w (fixed) | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) | Weight % | Effect | 95% low | 95% high | Leave-one-out: tau^2 |
| Rail trial, classroom-only arm | 1 | 0.0198 | 0.214 | 0.0458 | 21.8436 | 0.4326 | 0.0086 | 477.145 | 21.8436 | 0.4326 | 0.8343 | 1.02 | 0.6706 | 1.5514 | 0 |
| Ferreira 2025 | 1 | -0.0342 | 0.4801 | 0.2305 | 4.3381 | -0.1483 | 0.0051 | 18.8193 | 4.3381 | -0.1483 | 0.1657 | 0.9664 | 0.3771 | 2.4765 | 0 |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Studies (k) | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Q | 0.0106 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tau squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| I squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled y | 0.0109 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SE | 0.1954 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POOLED ESTIMATE (rate ratio) | 1.0109 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | 0.6892 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 1.4828 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Excludes no effect with any one study left out? | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RATING (protocol section 8) | Unsettled |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: SE with t distribution (never below DL) | 0.1954 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | 0.0844 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 12.1106 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, low | 0.7833 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same check without the floor, high | 1.3047 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Online format only: crew-rated safety climate (one study, nothing to pool) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | In? (1/0) | Estimate (y) | SE | Variance | w (fixed) | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) | Weight % | Effect | 95% low | 95% high | Leave-one-out: tau^2 |
| Estrada 2024 | 1 | 0.03 | 0.0816 | 0.0067 | 150.062 | 4.5019 | 0.1351 | 22518.8 | 150.062 | 4.5019 | 1 | 0.03 | -0.13 | 0.19 | 0 |
| (spare row) | 0 |   |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Studies (k) | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Q | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tau squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| I squared | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled y | 0.03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SE | 0.0816 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POOLED ESTIMATE (g) | 0.03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low | -0.13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high | 0.19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (3 more rows and more columns in the original file)

**Sheet: Scenarios**

| Other estimates: does the answer depend on one judgment? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Summary on top; workings for each line below. All formulas live. |   |   |   |   |   |   |   |   |   |
| Estimate | Studies | Effect | 95% low | 95% high | Excludes no effect? | I squared |   |   | Comment |
| Main estimate | 7 | 0.8963 | 0.7796 | 1.0303 | no | 0 |   |   | As Pool\_Injuries. |
| Second estimate: Quarles as published, Pastore put back | 8 | 0.7591 | 0.6399 | 0.9004 | yes | 0.3095 |   |   | Protocol section 6. Would be rated Promising. Both figures have a known fault that favors coaching. |
| Quarles as published, Pastore still out | 7 | 0.7895 | 0.6616 | 0.9422 | yes | 0.256 |   |   | Base year picked because it was bad. |
| Pastore put back, Quarles as recalculated | 8 | 0.8554 | 0.7507 | 0.9749 | yes | 0 |   |   | Recordables under a no-injury bonus. |
| Quarles left out altogether | 6 | 0.8813 | 0.7592 | 1.0231 | no | 0 |   |   | For readers who would not recalculate a published study. |
| Quarles: 2021-2022 rates only, no base period | 7 | 0.9003 | 0.7875 | 1.0293 | no | 0 |   |   | Another way to take out 2020. |
| Randomized trials only | 4 | 0.9059 | 0.7702 | 1.0655 | no | 0 |   |   | Best designs. |
| Studies new since v3 only | 3 | 0.9524 | 0.8083 | 1.1221 | no | 0 |   |   | Newer and larger studies show less. |
| Utilities only | 2 | 0.9612 | 0.8053 | 1.1473 | no | 0 |   |   | Closest to our own work. |
| No clustering correction (as v3 did it) | 7 | 0.8867 | 0.7833 | 1.0037 | no | 0 |   |   | Variance inflation 1.0. Interval too narrow; still reaches 1. |
| Clustering correction 1.4 | 7 | 0.8919 | 0.7811 | 1.0184 | no | 0 |   |   | Lower of the trial values. |
| Clustering correction by injuries per group | 7 | 0.8826 | 0.7668 | 1.0159 | no | 0 |   |   | Inflation = 1 + 0.18 x injuries per group, which fits all three trials that report it. |
| No clustering correction and Quarles left out | 6 | 0.8606 | 0.7498 | 0.9878 | yes | 0 |   |   | Excludes no effect: would be rated Promising. Shows the rating rests on handling clusters and Quarles properly. |
| Harcourt left out, no clustering correction | 6 | 0.8483 | 0.7238 | 0.9943 | yes | 0 |   |   | As above. |
| Nørgaard at 36 months instead of 12 | 7 | 0.9078 | 0.7991 | 1.0314 | no | 0 |   |   | Not a fair test after month 12. |
| Sawmill trial added from its abstract | 8 | 0.8907 | 0.7772 | 1.0206 | no | 0 |   |   | Getting the full text is unlikely to change the rating. |
| Climate: main estimate | 9 | 0.34 | 0.2557 | 0.4243 | yes | 0 |   |   | As Pool\_Climate. |
| Climate: no clustering correction (as v3) | 9 | 0.361 | 0.285 | 0.4369 | yes | 0 |   |   |   |
| Climate: intraclass correlation .20 | 9 | 0.3302 | 0.2422 | 0.4181 | yes | 0 |   |   |   |
| Climate: randomized trials only | 5 | 0.3092 | 0.2154 | 0.4031 | yes | 0 |   |   |   |
| Climate: six v3 studies with clustering correction | 6 | 0.3867 | 0.2684 | 0.5049 | yes | 0 |   |   |   |
| Without coaching, climate: what if the French study were added | 4 | 0.0815 | -0.0317 | 0.1946 | no | 0 |   |   | Illustration only. The abstract gives no interval; SE of 0.15 assumed for 36 crews. Still no clear gain, and a gain of 0.20 only just excluded. |
| WORKINGS |   |   |   |   |   |   |   |   |   |
| Main estimate |   |   |   |   |   |   |   |   |   |
| Study | y | SE | w | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) |   |
| Lindqvist 2008 | -0.3307 | 0.2682 | 13.9063 | -4.599 | 1.521 | 193.386 | 13.9063 | -4.599 |   |
| Brannigan 2011 | -0.3394 | 0.4006 | 6.2299 | -2.1143 | 0.7175 | 38.8112 | 6.2299 | -2.1143 |   |
| Devereaux 2015 | -0.218 | 0.2795 | 12.8017 | -2.7905 | 0.6083 | 163.884 | 12.8017 | -2.7905 |   |
| Nørgaard 2019 | -0.2357 | 0.2133 | 21.9736 | -5.1797 | 1.221 | 482.841 | 21.9736 | -5.1797 |   |
| Rail trial 2022-2025 | -0.1054 | 0.223 | 20.1149 | -2.1193 | 0.2233 | 404.61 | 20.1149 | -2.1193 |   |
| Harcourt 2025 | -0.0513 | 0.1012 | 97.5553 | -5.0039 | 0.2567 | 9517.03 | 97.5553 | -5.0039 |   |
| Quarles 2024 | 0.0061 | 0.1995 | 25.1236 | 0.1525 | 0.0009 | 631.194 | 25.1236 | 0.1525 |   |
| Q \| tau squared \| pooled y \| SE | 2.1769 | 0 | -0.1095 | 0.0711 |   |   |   |   |   |
| Second estimate: Quarles as published, Pastore put back |   |   |   |   |   |   |   |   |   |
| Study | y | SE | w | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) |   |
| Lindqvist 2008 | -0.3307 | 0.2682 | 13.9063 | -4.599 | 1.521 | 193.386 | 11.1493 | -3.6872 |   |
| Brannigan 2011 | -0.3394 | 0.4006 | 6.2299 | -2.1143 | 0.7175 | 38.8112 | 5.6085 | -1.9034 |   |
| Devereaux 2015 | -0.218 | 0.2795 | 12.8017 | -2.7905 | 0.6083 | 163.884 | 10.4279 | -2.273 |   |
| Nørgaard 2019 | -0.2357 | 0.2133 | 21.9736 | -5.1797 | 1.221 | 482.841 | 15.8 | -3.7244 |   |
| Rail trial 2022-2025 | -0.1054 | 0.223 | 20.1149 | -2.1193 | 0.2233 | 404.61 | 14.8156 | -1.561 |   |
| Harcourt 2025 | -0.0513 | 0.1012 | 97.5553 | -5.0039 | 0.2567 | 9517.03 | 35.6725 | -1.8298 |   |
| Quarles 2024, as published | -0.6162 | 0.1802 | 30.8101 | -18.9848 | 11.6981 | 949.262 | 19.9048 | -12.2651 |   |
| Pastore 2023 | -0.4943 | 0.1916 | 27.2478 | -13.4685 | 6.6574 | 742.44 | 18.3545 | -9.0726 |   |
| Q \| tau squared \| pooled y \| SE | 10.1381 | 0.0178 | -0.2757 | 0.0871 |   |   |   |   |   |
| Quarles as published, Pastore still out |   |   |   |   |   |   |   |   |   |
| Study | y | SE | w | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) |   |
| Lindqvist 2008 | -0.3307 | 0.2682 | 13.9063 | -4.599 | 1.521 | 193.386 | 11.6159 | -3.8415 |   |
| Brannigan 2011 | -0.3394 | 0.4006 | 6.2299 | -2.1143 | 0.7175 | 38.8112 | 5.7242 | -1.9427 |   |
| Devereaux 2015 | -0.218 | 0.2795 | 12.8017 | -2.7905 | 0.6083 | 163.884 | 10.8349 | -2.3618 |   |
| Nørgaard 2019 | -0.2357 | 0.2133 | 21.9736 | -5.1797 | 1.221 | 482.841 | 16.7536 | -3.9492 |   |
| Rail trial 2022-2025 | -0.1054 | 0.223 | 20.1149 | -2.1193 | 0.2233 | 404.61 | 15.651 | -1.649 |   |
| Harcourt 2025 | -0.0513 | 0.1012 | 97.5553 | -5.0039 | 0.2567 | 9517.03 | 40.9331 | -2.0996 |   |
| Quarles 2024, as published | -0.6162 | 0.1802 | 30.8101 | -18.9848 | 11.6981 | 949.262 | 21.4425 | -13.2126 |   |
| Q \| tau squared \| pooled y \| SE | 8.0649 | 0.0142 | -0.2363 | 0.0902 |   |   |   |   |   |
| Pastore put back, Quarles as recalculated |   |   |   |   |   |   |   |   |   |
| Study | y | SE | w | w\*y | w\*y^2 | w^2 | w\* (random) | w\*y (random) |   |
| Lindqvist 2008 | -0.3307 | 0.2682 | 13.9063 | -4.599 | 1.521 | 193.386 | 13.9063 | -4.599 |   |

… (186 more rows in the original file)

… (3 more sheets in the original file: Bridge\_v3\_v4, Company, Checks)

## Entry\_14\_v4\_2026-03-20.docx

[Open the file](output/Entry_14_v4_2026-03-20.docx) · Word document, 156 KB

#### Evidence File Entry 14: Supervisor safety coaching

| **Version**         | 4 (replaces v3, March 2022)                                                       |
|---------------------|-----------------------------------------------------------------------------------|
| **Prepared by**     | Marisol Haddad, Workforce Research                                                |
| **Searches run to** | February 28, 2026. Training without coaching was searched from January 2022 only. |
| **Next review due** | March 2028 (proposed: two years, because the injury question is open)             |
| **Used by**         | Field Operations; Safety; Regulatory Affairs                                      |

##### Question

Among front-line supervisors of field, plant or construction crews, does training in safety communication with follow-up coaching at the work site, compared with no such training, (a) lower recordable injuries and (b) improve safety climate as rated by crew members? Coached means at least two field contacts with someone who watches and gives feedback. **Sub-question, added because Field Operations asked:** does the same kind of training work without the follow-up, in a classroom or online?

##### Position statement (v4)

*Coaching crew supervisors in safety communication, with follow-up visits in the field, improves the safety climate that crews report. That finding is well established. Whether coaching also lowers recordable injuries is not settled. Seven studies point to about one in ten fewer, but the true effect could be anything from about one in five fewer to slightly more. The evidence no longer supports our earlier statement that coaching cuts recordable injuries by a third. Supervisor training without follow-up coaching, in a classroom or online, has not been shown to improve that climate. Too little is known about its effect on injuries. These findings come from other employers. We have not measured the effect of our own program.*

##### Ratings

| **Outcome**                                     | **Studies** | **Pooled estimate (95% CI)**   | **I²** | **Rating**              | **In v3**   |
|-------------------------------------------------|-------------|--------------------------------|--------|-------------------------|-------------|
| **With coaching, against no training**          |             |                                |        |                         |             |
| Recordable injuries                             | 7           | Rate ratio 0.90 (0.78 to 1.03) | 0%     | **Unsettled**           | Established |
| Second estimate, two flawed results put back in | 8           | Rate ratio 0.76 (0.64 to 0.90) | 31%    | Not used for the rating | \-          |
| Crew safety climate                             | 9           | g = 0.34 (0.26 to 0.42)        | 0%     | **Established**         | Established |
| **Without coaching, against no training**       |             |                                |        |                         |             |
| Crew safety climate                             | 3           | g = 0.04 (-0.08 to 0.17)       | 0%     | **Not supported**       | Not asked   |
| Recordable injuries                             | 2           | Rate ratio 1.01 (0.69 to 1.48) | 0%     | **Unsettled**           | Not asked   |

A rate ratio below 1 means fewer injuries. g above 0 means better climate; 0.20 is the least that would matter.

##### Studies

| **Study**                     | **Setting**                                      | **Design**               | **Injuries: rate ratio**      | **Climate: g**    | **Risk of bias, and the main reason**                     |
|-------------------------------|--------------------------------------------------|--------------------------|-------------------------------|-------------------|-----------------------------------------------------------|
| **Coached programs**          |                                                  |                          |                               |                   |                                                           |
| Lindqvist 2008                | Paper mills, Finland, Sweden                     | Comparison, 36 crews     | 0.72 (0.42-1.22)              | 0.44 (0.16-0.72)  | Moderate. Not randomized; two mills a side                |
| Brannigan 2011                | Electrical contractor, US                        | Randomized, 28 crews     | 0.71 (0.32-1.56)              | 0.39 (0.05-0.72)  | Low. Randomized; full follow-up                           |
| Castellanos 2013              | Meat processing, US                              | Comparison, 16 crews     | \-                            | 0.52 (0.10-0.93)  | Moderate. Not randomized; one plant                       |
| Devereaux 2015                | Public works, Canada                             | Comparison, 30 depts     | 0.80 (0.46-1.39)              | \-                | Moderate. Not randomized; hours now corrected             |
| Hsieh 2017                    | Steel service centers, US                        | Randomized, 40 crews     | \-                            | 0.31 (0.10-0.52)  | Low. Randomized; analysis allows for crews                |
| Nørgaard 2019                 | Offshore yards, Denmark                          | Randomized, 64 crews     | 0.79 (0.52-1.20)              | 0.36 (0.12-0.60)  | Low. Blind coding; first 12 months only                   |
| Tran-Whitlock 2020            | Water utility, US                                | Comparison, 12 crews     | \-                            | 0.58 (0.07-1.09)  | Moderate. Not randomized; small                           |
| Rail trial 2022-25 \*         | Freight railway, North America                   | Randomized, 32 sections  | 0.90 (0.58-1.39)              | 0.34 (0.07-0.61)  | Injuries low: audited returns. Climate moderate: 35% lost |
| Harcourt 2025 \*              | Electricity distribution, UK, Ireland, Australia | Randomized, 148 depots   | 0.95 (0.78-1.16)              | 0.27 (0.13-0.41)  | Low. Plan set in advance; blind coding                    |
| Quarles 2024 \*               | Gas and electric utility, US                     | Comparison, 22 districts | 1.01 (0.68-1.49) recalculated | \-                | Moderate as recalculated; high as published (0.54)        |
| Adeyemi 2024 \*               | Food packaging, UK                               | Comparison, 14 crews     | \-                            | 0.39 (-0.08-0.86) | Moderate. One plant a side                                |
| **Training without coaching** |                                                  |                          |                               |                   |                                                           |
| Rail trial, classroom arm \*  | As above                                         | Randomized, 32 sections  | 1.02 (0.67-1.55)              | 0.07 (-0.20-0.34) | As above                                                  |
| Ferreira 2025 \*              | Pipelines, Canada; one day                       | Randomized, 44 crews     | 0.97 (0.38-2.48)              | 0.06 (-0.21-0.33) | Low. 91% of crew members replied                          |
| Estrada 2024 \*               | Telecom, water, US; three hours online           | Randomized, 62 crews     | Not collected                 | 0.03 (-0.13-0.19) | Low. Randomized; analysis allows for crews                |

\* New in v4. The search gave 75 records: 6 included, 6 further reports of included studies, 1 correction, 10 duplicates, 51 excluded, 1 awaited. Full reasons and data are in the workbook.

##### Synthesis

**Injuries.** The seven studies agree with one another, and together they lean toward a small fall. But the interval includes no effect, whichever study is left out. The four randomized trials alone give 0.91 (0.77 to 1.07). The three new studies alone give 0.95 (0.81 to 1.12). The two utility studies, closest to our work, give 0.96 (0.81 to 1.15). Smaller, older studies show the larger falls. Some real benefit may be hidden: in Harcourt, coached crews filed 62 percent more near-miss reports, and injuries with seven or more days away were fewer (0.79, 0.56 to 1.11). That could also be chance.

(picture: Forest plot of injury rate ratios (pooled 0.90, 0.78 to 1.03) and crew climate effects (pooled 0.34, 0.26 to 0.42) for coached programs)

Coached programs against no training. Line = 95% interval; larger square = more weight; orange = new in v4; diamond = all studies together.

**Climate.** All nine studies favor coaching, and the result holds with any one left out. Better climate should not be read as fewer injuries. One panel study found that climate predicts later injuries only weakly (Osei & Marchand, 2024).

**Without coaching.** Three randomized trials show no gain that crews notice. In the rail trial the same classroom day was given with and without field visits, and only the version with visits moved crew ratings. The evidence on the online format is one trial.

**Judgments we made, and why**

- **Quarles: recalculated.** The company put its eleven worst districts of 2020 into coaching, then measured the fall from 2020. Those districts had 126 injuries that year against 73 to 79 in each of the three years before. A group picked at its worst usually falls back on its own. Measured from 2017-2019, the program made no difference (1.01). Leaving the study out gives 0.88 (0.76 to 1.02).

- **Pastore (ports, 0.61): excluded.** Coached terminals also began a cash bonus for gangs with no recordable injury. Recordables and near-miss reports fell; days-away cases and clinic visits did not. That looks like less reporting. Pastore and the published Quarles figure appear only in the second estimate. With them the rating would be Promising. This is the judgment that matters most.

- **Rail trial: one study, not three.** Okonjo (2022), Bellamy (2023) and Sundaram (2025) report the same 48 sections. We used the longest injury follow-up and the 9-month climate result.

- **Nørgaard: first 12 months kept.** Its three-year report says the gain faded. But the comparison crews were trained from month 13, so later years compare trained crews with trained crews. They cannot show fading.

- **Figures not taken as printed.** Adeyemi’s table labels standard errors as standard deviations. Ferreira’s headline gain (0.58) is supervisors rating their own crews; the crews saw almost none (0.06).

- **Clustering.** Injuries and opinions bunch within crews. Where a study ignored this we widened its interval (injury variance times 1.9; climate intraclass correlation 0.10), using values from the large trials. Without the widening the main injury result is 0.89 (0.78 to 1.004), still Unsettled, though only just. Without it, leaving out Quarles or Harcourt would make it Promising.

- **Not pooled.** van Aalst & Kimura’s review (0.66) reuses our v3 studies with the uncorrected Devereaux figure and adds four without a comparison group. It does not confirm our old number. A sawmill trial (Thibodeau; 0.78, 0.41 to 1.48) could not be obtained; adding its abstract figure gives 0.89 (0.78 to 1.02). A French-language study of a two-day course (Asante; climate gain 0.30) is out under the protocol and points the other way from our sub-question result.

**Limits.** The seven v3 papers are in off-site storage, so their figures come from the v3 workbook. Training without coaching was not searched for before 2022.

##### What has changed since v3, and why

The injury rating drops from Established to Unsettled. The estimate moved from 0.67 to 0.90 in these steps:

| **Step**             | **Rate ratio (95% CI)** | **Why**                                                                                                                                |
|----------------------|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| v3 as published      | 0.67 (0.54-0.83)        | Four studies                                                                                                                           |
| Correct Devereaux    | 0.76 (0.61-0.94)        | The authors’ 2023 correction: hours of seasonal employees had been left out for comparison departments. Their result is 0.80, not 0.52 |
| Allow for clustering | 0.77 (0.59-1.00)        | Three older studies had intervals that were too narrow                                                                                 |
| Add new studies      | 0.90 (0.78-1.03)        | Rail trial, then Harcourt (0.88), then Quarles as recalculated                                                                         |

The climate rating is unchanged. The estimate falls from 0.41 to 0.34. v3 used the Devereaux figure as it then stood; the authors’ correction came out a year later.

##### What it means for the company

###### Answer to Field Operations: can a three-hour online course replace coaching?

**No. The research does not back the swap, and the course should not be credited with any fall in injuries.**

- In the one trial of a three-hour online course for field supervisors, supervisors learned a lot and crews noticed no change. Injuries were not counted. What moves crews is someone watching and giving feedback on the job, and that is what the proposal removes.

- The 33 percent was never about online training. It was our figure for coaching, it was too high, and it cannot be taken off the 42. Every one of those 42 happened with coaching in place.

- The vendor’s 44 percent is the best of three clients, chosen from those that signed up after a bad year, with nobody to compare them to.

| **Recordable injuries a year, our field crews**  | **Best estimate**       | **Range the research allows** |
|--------------------------------------------------|-------------------------|-------------------------------|
| Keep coaching (our average for 2021-2025)        | 34                      | Base figure                   |
| Stop coaching, use the online course             | 38                      | 33 to 44                      |
| **Difference: the figure for the council paper** | **about 4 more a year** | **1 fewer to 10 more**        |
| February 24 proposal                             | 14 fewer a year         | Not supported                 |

How we got there: the research puts injuries with coaching about a tenth below injuries without it. Our 34 a year already includes whatever coaching does, so taking it away means about 38. This assumes the online course neither lowers nor raises injuries, and that our crews respond like those studied. We used the five-year average because 42 was a high year. Nobody has studied what happens when coaching stops, so we cannot say how soon the change would come. If only the four September districts switched, expect 1 or 2 more a year, not 4.

**The September pilot would probably look like a success even if the course does nothing.** The four districts were picked for a bad 2025: 25 injuries between them, against a usual 11. If they only go back to normal, that is 14 fewer with no new training at all. The most favorable utility study made the same mistake. The rise is also larger than luck usually explains, so find out what happened in those districts before changing anything.

**What we recommend**

- **Keep the workshop and the six monthly ride-alongs.** The case rests on better climate, and more open reporting in the largest trial, with a possible modest fall in injuries.

- **Use the online course, if wanted, as preparation for coaching** and not in place of it.

- **If cost has to come down, test the quarterly ride-alongs that follow.** The programs studied gave 3 to 10 field contacts in all, so nothing tells us whether open-ended quarterly visits add anything. Draw crews by lot to keep or drop them, and compare crew ratings after six months. Our 118 crews are enough for that. One year of injury counts is not.

- **Recheck the saving.** On the proposal’s figures it is about \$503,000 a year, but \$412,000 of that is four coaches who move to other posts.

- **Do not rely on supervisor training alone to bring down 42.** Even at the favorable end of the research, coaching prevents about one injury in five.

###### For Regulatory Affairs: the 2026 safety plan

- Take the 33 percent line out of the draft. Quote the v4 position statement whole. Check whether earlier filings used the old line and, if so, whether they need correcting.

- Do not credit our own record to coaching. Our rate in 2021-2025 was 19 percent below 2014-2017, but it was falling before coaching began in April 2018, and the industry trend of about 3 percent a year (Dietrich & Salo, 2022) would give about 20 percent. Near-miss reports doubled in 2018, but the phone app arrived a month before coaching did.

##### Change log

| **Version** | **Date** | **Change**                                                                                                                                                                                                                        |
|-------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1           | Nov 2017 | First entry. Three studies.                                                                                                                                                                                                       |
| 2           | Oct 2019 | Nørgaard et al. added. Injury rating moved from Promising to Established.                                                                                                                                                         |
| 3           | Mar 2022 | Tran-Whitlock added. Text shortened. Ratings unchanged.                                                                                                                                                                           |
| 4           | Mar 2026 | Protocol rev. 4 applied. Devereaux corrected. Four coached studies added, and a sub-question on training without coaching. Injury rating moved from Established to Unsettled. Position statement rewritten; 33 percent withdrawn. |

##### References

Adeyemi, F., & Crouch, S. (2024). Talking safety on the line: A field study of supervisor coaching in food packaging. *Applied Crew and Team Research, 9*(3), 211-224.

Asante, Y., & Morin, C. (2023). Formation des superviseurs et climat de sécurité dans le bâtiment. *Revue francophone de prévention*. \[Not included: in French\]

Bellamy, C., Rennick, J., & Okonjo, T. (2023). Does coaching add to classroom training? Crew safety climate in a three-arm field experiment with track and signal supervisors. *Journal of Occupational Behavior and Safety, 28*(3), 240-258. \[Rail trial, climate\]

CrewLead Systems, Inc. (2025). *SafeTalk Online: Proven results for field supervisors* (Client Outcomes Brief CO-2025-04). \[Not included: sales material\]

Devereaux, P., Lamontagne, G., & Fitch, R. (2015). Supervisor safety communication and injuries in municipal public works. *Work, Injury & Prevention*.

Devereaux, P., Lamontagne, G., & Fitch, R. (2023). Corrigendum to “Supervisor safety communication and injuries in municipal public works” (2015). *Work, Injury & Prevention*.

Dietrich, M., & Salo, P. (2022). National injury trends in energy distribution, 2005-2020. *Work, Injury & Prevention*. \[Context; read in abstract\]

Estrada, M., & Kowalczyk, J. (2024). Online safety communication training for field supervisors: A cluster-randomized trial. *Applied Crew and Team Research, 9*(1), 31-47.

Ferreira, I., Whitcombe, D., & Nakagawa, K. (2025). One day is enough? Safety climate after a single-day course for pipeline supervisors. *Field Operations Research Letters, 6*(2), 88-99.

Harcourt, I., Nwachukwu, C., Byrne, A., & Tolland, C. (2025). Supervisor safety coaching in electricity distribution: A pragmatic cluster-randomised trial in 148 depots. *Journal of Occupational Behavior and Safety, 30*(4), 377-398.

Holm, M., Nørgaard, A., & Jespersen, L. (2023). Three years on: Long-term injury outcomes of supervisor safety-dialogue training in offshore fabrication. *Scandinavian Journal of Work Practice, 31*(2), 118-131. \[Nørgaard trial, later report\]

Nørgaard, A., Kjær, P., & Holm, M. (2019). Safety dialogue training for foremen: A cluster-randomised trial. *Scandinavian Journal of Work Practice, 27*, 201-219.

Okonjo, T. (2022). *Coaching the foreman: Leader communication, crew perceptions and injury in railway maintenance-of-way work* \[Doctoral dissertation, Lakehead Institute of Technology\]. \[Rail trial, first report\]

Osei, B., & Marchand, T. (2024). Does safety climate predict injury or does injury predict climate? A four-wave panel study. *International Review of Safety Psychology*. \[Context; read in abstract\]

Pastore, G., & Grünwald, H. (2023). Foreman coaching and injury reduction in container terminals: A two-year comparison. *International Review of Safety Psychology, 12*(1), 55-70. \[Excluded; second estimate only\]

Quarles, R., Dempsey, M., & Yoon, H. (2024). Supervisor safety coaching and recordable injuries in a multi-state gas and electric utility: A controlled evaluation. *Work, Injury & Prevention, 18*(4), 402-417.

Sundaram, P., & Rennick, J. (2025). Recordable injuries after supervisor training with and without field coaching: 24-month results for maintenance-of-way employees of a Class I railway. *Work, Injury & Prevention, 19*(2), 133-149. \[Rail trial, injuries\]

Thibodeau, L., & Arsenault, M. (2025). Coaching sawmill supervisors in safety talk: A cluster-randomised trial in 22 crews. *Forest Products Safety Review*. \[Awaited; read in abstract\]

van Aalst, P., & Kimura, N. (2024). Safety training for supervisors and workplace injuries: A meta-analysis. *International Review of Safety Psychology, 13*(2), 160-185. \[Read for its reference list; not pooled\]

**Carried forward from v3; titles and journals are not in the v3 file and will be added when the papers come back from storage:** Brannigan & Oyelaran (2011); Castellanos, Reuter & Pike (2013); Hsieh & Marchetti (2017); Lindqvist, Aho & Tamm (2008); Tran-Whitlock (2020, dissertation).
