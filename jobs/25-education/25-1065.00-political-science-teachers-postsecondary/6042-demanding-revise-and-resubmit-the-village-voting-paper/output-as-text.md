# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/expected\_results/figure\_1.png

[Open the file](output/code/expected_results/figure_1.png) · picture, 178 KB

Picture, 1950 x 900 pixels (178 KB).

## code/expected\_results/figure\_1\_all\_vap.csv

[Open the file](output/code/expected_results/figure_1_all_vap.csv) · CSV table, 1 KB

| year | fell through | never offered | opened |
|---|---|---|---|
| 2008 | 57.16 | 54.86 | 57.25 |
| 2010 | 52.49 | 50.75 | 54.58 |
| 2012 | 55.58 | 53.43 | 56.95 |
| 2014 | 49.47 | 53.11 | 50.98 |
| 2016 | 53.22 | 57.12 | 53.98 |
| 2018 | 53.73 | 52.02 | 55.3 |
| 2020 | 57.53 | 58.81 | 58.43 |
| 2022 | 49.11 | 50.43 | 52.86 |
| 2024 | 54.85 | 54.84 | 57.21 |

## code/expected\_results/figure\_1\_row\_reg.csv

[Open the file](output/code/expected_results/figure_1_row_reg.csv) · CSV table, 1 KB

| year | fell through | never offered | opened |
|---|---|---|---|
| 2008 | 56.64 | 54.15 | 57.31 |
| 2010 | 52.22 | 50.82 | 55.19 |
| 2012 | 54.8 | 52.5 | 56.43 |
| 2014 | 48.37 | 52.33 | 50.03 |
| 2016 | 51.46 | 54.99 | 47.99 |
| 2018 | 44.66 | 43.7 | 39.41 |
| 2020 | 37.95 | 38.83 | 33.35 |
| 2022 | 38.87 | 40.16 | 34.5 |
| 2024 | 42.87 | 42.85 | 36.99 |

## code/expected\_results/figure\_2.png

[Open the file](output/code/expected_results/figure_2.png) · picture, 113 KB

Picture, 1950 x 900 pixels (113 KB).

## code/expected\_results/results.json

[Open the file](output/code/expected_results/results.json) · JSON data, 20 KB

```
{
 "n communities: opened": 40.0,
 "n communities: fell through": 31.0,
 "n communities: never offered": 69.0,
 "n opened for 2016": 22.0,
 "n offers fell through, round 2015": 18.0,
 "n opened for 2018": 14.0,
 "n offers fell through, round 2017": 10.0,
 "n opened for 2022": 4.0,
 "n offers fell through, round 2021": 3.0,
 "coverage, lowest district-year (%)": 98.79107253564786,
 "coverage, highest district-year (%)": 99.32773109243698,
 "ballots outside precinct rows, 2008-14 (%)": 12.288392878828358,
 "ballots outside precinct rows, 2018-24 (%)": 26.384529599098638,
 "ballots outside precinct rows, 2020 (%)": 35.87401439096902,
 "Election Day credit / precinct row, site open (%)": 99.05033238366572,
 "Election Day credit / precinct row, no site open (%)": 99.01560641874532,
 "submitted (1) baseline, HC1|b": -7.422986704192534,
 "submitted (1) baseline, HC1|se": 0.6855901622942504,
 "submitted (1) baseline, HC1|lo": -8.766743422289265,
 "submitted (1) baseline, HC1|hi": -6.079229986095804,
 "submitted (2) without 2020, HC1|b": -7.632780942356445,
 "submitted (2) without 2020, HC1|se": 0.7249987590212125,
 "submitted (2) without 2020, HC1|lo": -9.053778510038022,
 "submitted (2) without 2020, HC1|hi": -6.2117833746748685,
 "submitted (3) weighted by registered, HC1|b": -7.795836927299891,
 "submitted (3) weighted by registered, HC1|se": 0.7244267502734675,
 "submitted (3) weighted by registered, HC1|lo": -9.215713357835886,
 "submitted (3) weighted by registered, HC1|hi": -6.375960496763894,
 "submitted (1), clustered by community|b": -7.422986704192534,
 "submitted (1), clustered by community|se": 0.8806465655700789,
 "submitted (1), clustered by community|lo": -9.14905397270989,
 "submitted (1), clustered by community|hi": -5.69691943567518,
 "mean 2008-16: precinct row / registered": 53.02241575863678,
 "mean 2018-24: precinct row / registered": 39.79882409009453,
 "mean 2008-16: precinct row / VAP": 47.77997719805782,
 "mean 2018-24: precinct row / VAP": 40.991016823496345,
 "mean 2008-16: all ballots / registered": 59.993574421660504,
 "mean 2018-24: all ballots / registered": 52.960368492676594,
 "mean 2008-16: all ballots / VAP": 54.04933687888425,
 "mean 2018-24: all ballots / VAP": 54.52699274374407,
 "mean 2008-16: registered / VAP": 90.32157042773045,
 "mean 2018-24: registered / VAP": 103.2716039824222,
 "registered / VAP 2016": 90.26059863242426,
 "registered / VAP 2018": 102.23608602715527,
 "communities with registered > VAP, 2016": 4.0,
 "communities with registered > VAP, 2024": 102.0,
 "T1|opened|False|Election Day": 48.63164015579087,
 "T1|opened|False|Early in person": 1.220072895295802,
 "T1|opened|False|By mail": 4.425160137380222,
 "T1|opened|False|Question": 0.40085111207614077,
 "T1|opened|False|All ballots": 54.677724300543034,
 "T1|opened|False|Community-elections": 186.0,
 "T1|opened|True|Election Day": 36.71036248870168,
 "T1|opened|True|Early in person": 11.887796604992056,
 "T1|opened|True|By mail": 6.041896547569511,
 "T1|opened|True|Question": 1.2895243269803636,
 "T1|opened|True|All ballots": 55.92957996824362,
 "T1|opened|True|Community-elections": 174.0,
 "T1|fell through|False|Election Day": 47.019959202685875,
 "T1|fell through|False|Early in person": 1.3131729605756726,
 "T1|fell through|False|By mail": 4.812200677124766,
 "T1|fell through|False|Question": 0.46744055589215716,
 "T1|fell through|False|All ballots": 53.61277339627847,
 "T1|fell through|False|Community-elections": 143.0,
 "T1|fell through|True|Election Day": 42.828830995446665,
 "T1|fell through|True|Early in person": 2.1379763223702244,
 "T1|fell through|True|By mail": 8.109739175946766,
 "T1|fell through|True|Question": 0.6794610313282242,
 "T1|fell through|True|All ballots": 53.75600752509189,
 "T1|fell through|True|Community-elections": 136.0,
 "early as share of all ballots, site open (%)": 21.779902211194628,
 "early as share of all ballots, before opening (%)": 2.2438811506709824,
 "S1|opened|Communities": 40.0,
 "S1|opened|Voting-age population, mean": 273.4277777777778,
 "S1|opened|Registered voters, mean": 263.4472222222222,
 "S1|opened|Miles to nearest hub, mean": 72.2,
 "S1|opened|Turnout 2008-2014, all ballots / VAP (%)": 54.93948984976532,
 "S1|opened|Turnout 2018-2024, all ballots / VAP (%)": 55.952220348138574,
 "S1|fell through|Communities": 31.0,
 "S1|fell through|Voting-age population, mean": 261.1290322580645,
 "S1|fell through|Registered voters, mean": 252.70250896057348,
 "S1|fell through|Miles to nearest hub, mean": 75.74193548387096,
 "S1|fell through|Turnout 2008-2014, all ballots / VAP (%)": 53.67636756336049,
 "S1|fell through|Turnout 2018-2024, all ballots / VAP (%)": 53.80492232040884,
 "S1|never offered|Communities": 69.0,
 "S1|never offered|Voting-age population, mean": 274.4428341384863,
 "S1|never offered|Registered voters, mean": 264.54589371980677,
 "S1|never offered|Miles to nearest hub, mean": 68.55072463768116,
 "S1|never offered|Turnout 2008-2014, all ballots / VAP (%)": 53.03747435606566,
 "S1|never offered|Turnout 2018-2024, all ballots / VAP (%)": 54.02518229370945,
 "median miles to hub": 62.0,
 "mean voting-age population, all communities": 271.2047619047619,
 "mean drop used for ranking: opened": -7.83,
 "mean drop used for ranking: fell through": -8.216129032258063,
 "offers fell through, reason: official": 16.0,
 "offers fell through, reason: space": 9.0,
 "offers fell through, reason: trainer": 2.0,
 "offers fell through, reason: council": 4.0,
 "TWFE, never had a site | row_reg|b": -7.422406589405163,
 "TWFE, never had a site | row_reg|se": 0.8806454507701026,
 "TWFE, never had a site | row_reg|lo": -9.148471672914564,
 "TWFE, never had a site | row_reg|hi": -5.696341505895762,
 "TWFE, never had a site | row_vap|b": -7.866437077363641,
 "TWFE, never had a site | row_vap|se": 0.8387100294829755,
 "TWFE, never had a site | row_vap|lo": -9.510308735150273,
 "TWFE, never had a site | row_vap|hi": -6.222565419577009,
 "TWFE, never had a site | all_reg|b": 1.299124214472579,
 "TWFE, never had a site | all_reg|se": 0.8110741756077485,
 "TWFE, never had a site | all_reg|lo": -0.29058116971860803,
 "TWFE, never had a site | all_reg|hi": 2.888829598663766,
 "TWFE, never had a site | all_vap|b": 0.7338358103664953,
 "TWFE, never had a site | all_vap|se": 0.7627229855187759,
 "TWFE, never had a site | all_vap|lo": -0.7611012412503055,
 "TWFE, never had a site | all_vap|hi": 2.228772861983296,
 "CS, never had a site | row_reg|b": -1.5799488054513418,
 "CS, never had a site | row_reg|se": 1.1294098569135351,
 "CS, never had a site | row_reg|lo": -3.7935921250018705,
 "CS, never had a site | row_reg|hi": 0.6336945140991872,
 "CS, never had a site | row_vap|b": -2.5423273247113394,
 "CS, never had a site | row_vap|se": 1.0203708380147836,
 "CS, never had a site | row_vap|lo": -4.542254167220316,
 "CS, never had a site | row_vap|hi": -0.5424004822023636,
 "CS, never had a site | all_reg|b": 7.876670507757928,
 "CS, never had a site | all_reg|se": 0.9874317284364854,
 "CS, never had a site | all_reg|lo": 5.941304320022416,
 "CS, never had a site | all_reg|hi": 9.81203669549344,
 "CS, never had a site | all_vap|b": 6.770932152143262,
 "CS, never had a site | all_vap|se": 0.8737816061985814,
 "CS, never had a site | all_vap|lo": 5.058320203994042,
 "CS, never had a site | all_vap|hi": 8.48354410029248,
 "CS, offers fell through | row_reg|b": -6.8973998868778015,
 "CS, offers fell through | row_reg|se": 1.4437594276885473,
 "CS, offers fell through | row_reg|lo": -9.727168365147353,
 "CS, offers fell through | row_reg|hi": -4.067631408608249,
 "CS, offers fell through | row_vap|b": -7.709295917465372,
 "CS, offers fell through | row_vap|se": 1.272886611977663,
 "CS, offers fell through | row_vap|lo": -10.20415367694159,
 "CS, offers fell through | row_vap|hi": -5.214438157989153,
 "CS, offers fell through | all_reg|b": 1.9127619484358258,
 "CS, offers fell through | all_reg|se": 1.22270614474718,
 "CS, offers fell through | all_reg|lo": -0.4837420952686473,
 "CS, offers fell through | all_reg|hi": 4.309265992140299,
 "CS, offers fell through | all_vap|b": 0.872483791124918,
 "CS, offers fell through | all_vap|se": 1.0829845816333825,
 "CS, offers fell through | all_vap|lo": -1.2501659888765118,
 "CS, offers fell through | all_vap|hi": 2.9951335711263476,
 "CS, offers fell through, no 2020 | row_reg|b": -6.65950138709721,
 "CS, offers fell through, no 2020 | row_reg|se": 1.4912484256883827,
 "CS, offers fell through, no 2020 | row_reg|lo": -9.58234830144644,
 "CS, offers fell through, no 2020 | row_reg|hi": -3.73665447274798,
 "CS, offers fell through, no 2020 | row_vap|b": -7.515816961848757,
 "CS, offers fell through, no 2020 | row_vap|se": 1.3455911148657675,
 "CS, offers fell through, no 2020 | row_vap|lo": -10.153175546985661,
 "CS, offers fell through, no 2020 | row_vap|hi": -4.878458376711853,
 "CS, offers fell through, no 2020 | all_reg|b": 2.5847848808231046,
 "CS, offers fell through, no 2020 | all_reg|se": 1.3254920446411804,
 "CS, offers fell through, no 2020 | all_reg|lo": -0.013179526673608777,
 "CS, offers fell through, no 2020 | all_reg|hi": 5.182749288319818,
 "CS, offers fell through, no 2020 | all_vap|b": 1.5754298686568968,
 "CS, offers fell through, no 2020 | all_vap|se": 1.2046528417935107,
 "CS, offers fell through, no 2020 | all_vap|lo": -0.7856897012583843,
 "CS, offers fell through, no 2020 | all_vap|hi": 3.936549438572178,
 "component: Election Day|b": -7.616726051219079,
 "component: Election Day|se": 1.2466356449400182,
 "component: Election Day|lo": -10.060131915301515,
 "component: Election Day|hi": -5.1733201871366425,
 "component: Election Day, no 2020|b": -7.340464501518637,
 "component: Election Day, no 2020|se": 1.334456935525463,
 "component: Election Day, no 2020|lo": -9.956000095148545,
 "component: Election Day, no 2020|hi": -4.72492890788873,
 "component: early|b": 9.803336874100827,
 "component: early|se": 0.4812632967838823,
 "component: early|lo": 8.860060812404418,
 "component: early|hi": 10.746612935797236,
 "component: early, no 2020|b": 8.98185071075168,
 "component: early, no 2020|se": 0.44569008582115927,
 "component: early, no 2020|lo": 8.108298142542207,
 "component: early, no 2020|hi": 9.855403278961152,
 "component: mail|b": -1.8892195751177696,
 "component: mail|se": 0.4822421204677766,
 "component: mail|lo": -2.834414131234612,
 "component: mail|hi": -0.9440250190009275,
 "component: mail, no 2020|b": -0.7521373066158014,
 "component: mail, no 2020|se": 0.4683982300658864,
 "component: mail, no 2020|lo": -1.6701978375449387,
 "component: mail, no 2020|hi": 0.16592322431333595,
 "component: question|b": 0.5750925433609403,
 "component: question|se": 0.13460144777129981,
 "component: question|lo": 0.31127370572919266,
 "component: question|hi": 0.8389113809926879,
 "component: question, no 2020|b": 0.6861809660396547,
 "component: question, no 2020|se": 0.1429785709347307,
 "component: question, no 2020|lo": 0.40594296700758253,
 "component: question, no 2020|hi": 0.966418965071727,
 "permutation p, headline": 0.4283,
 "p, headline (normal)": 0.42045679608357633,
 "smallest effect detectable, 80% power": 3.0323568285734708,
 "base last, control never | all_vap|b": 6.770932152143262,
 "base last, control never | all_vap|se": 0.8737816061985814,
 "base last, control never | all_vap|lo": 5.058320203994042,
 "base last, control never | all_vap|hi": 8.48354410029248,
 "base last, control never | row_reg|b": -1.5799488054513418,
 "base last, control never | row_reg|se": 1.1294098569135351,
 "base last, control never | row_reg|lo": -3.7935921250018705,
 "base last, control never | row_reg|hi": 0.6336945140991872,
 "base all, control never | all_vap|b": 0.6144683756118963,
 "base all, control never | all_vap|se": 0.7052905567324662,
 "base all, control never | all_vap|lo": -0.7679011155837374,
 "base all, control never | all_vap|hi": 1.99683786680753,

… (the rest is in the original file)
```

## code/expected\_results/results\_log.txt

[Open the file](output/code/expected_results/results_log.txt) · text, 15 KB

```
================================================================================================
1. DATA CHECKS
================================================================================================
n communities: opened                                   40   text; Table 1; S2
n communities: fell through                             31   text; Table 1; S2
n communities: never offered                            69   text; Table 1; S2
n opened for 2016                                       22   text (counts only)
n offers fell through, round 2015                       18   text (counts only)
n opened for 2018                                       14   text (counts only)
n offers fell through, round 2017                       10   text (counts only)
n opened for 2022                                        4   text (counts only)
n offers fell through, round 2021                        3   text (counts only)

Table S1. Certified counts and voter-file counts, four districts (incl. six by-mail precincts)
year                                  2008     2010     2012     2014     2016     2018     2020     2022     2024
Precinct rows                      18652.0  17776.0  18398.0  17401.0  17870.0  16853.0  14883.0  15560.0  16734.0
Credited, Election Day             18453.0  17596.0  18227.0  17257.0  17696.0  16680.0  14736.0  15413.0  16558.0
Early voting line                    484.0    438.0    501.0    456.0   1041.0   1536.0   2744.0   1851.0   2109.0
Credited, early                      484.0    435.0    490.0    453.0   1033.0   1532.0   2716.0   1833.0   2088.0
Absentee line                       1919.0   1711.0   2025.0   1923.0   2348.0   2344.0   5019.0   2735.0   3067.0
Credited, by mail                   1900.0   1697.0   2004.0   1902.0   2325.0   2319.0   4975.0   2708.0   3040.0
Question line                        189.0    132.0    167.0    174.0    244.0    270.0    563.0    318.0    393.0
Credited, question                   186.0    132.0    166.0    172.0    244.0    266.0    556.0    311.0    388.0
District totals                    21244.0  20057.0  21091.0  19954.0  21503.0  21003.0  23209.0  20464.0  22303.0
Credited, all                      21023.0  19860.0  20887.0  19784.0  21298.0  20797.0  22983.0  20265.0  22074.0
Credited / certified (%)              99.0     99.0     99.0     99.1     99.0     99.0     99.0     99.0     99.0
Ballots not in a precinct row (%)     12.2     11.4     12.8     12.8     16.9     19.8     35.9     24.0     25.0
coverage, lowest district-year (%)                    98.8   S text
coverage, highest district-year (%)                   99.3   S text
ballots outside precinct rows, 2008-14 (%)            12.3   text
ballots outside precinct rows, 2018-24 (%)            26.4   text
ballots outside precinct rows, 2020 (%)               35.9   text
Election Day credit / precinct row, site open (%)        99.1   S text
Election Day credit / precinct row, no site open (%)        99.0   S text
Offer rule reproduced from the voter file: all 71 offers, in rank order, in all three rounds.

================================================================================================
2. THE RESULT AS FIRST SUBMITTED
================================================================================================
submitted (1) baseline, HC1                                 -7.42  (0.69)  [ -8.77, -6.08]   letter; Table 2
submitted (2) without 2020, HC1                             -7.63  (0.72)  [ -9.05, -6.21]   check
submitted (3) weighted by registered, HC1                   -7.80  (0.72)  [ -9.22, -6.38]   check
submitted (1), clustered by community                       -7.42  (0.88)  [ -9.15, -5.70]   Table 2; letter 2.2
mean 2008-16: precinct row / registered               53.0   text; letter 1.4
mean 2018-24: precinct row / registered               39.8   text; letter 1.4
mean 2008-16: precinct row / VAP                      47.8   text; letter 1.4
mean 2018-24: precinct row / VAP                      41.0   text; letter 1.4
mean 2008-16: all ballots / registered                60.0   text; letter 1.4
mean 2018-24: all ballots / registered                53.0   text; letter 1.4
mean 2008-16: all ballots / VAP                       54.0   text; letter 1.4
mean 2018-24: all ballots / VAP                       54.5   text; letter 1.4
mean 2008-16: registered / VAP                        90.3   text; letter 1.4
mean 2018-24: registered / VAP                       103.3   text; letter 1.4
registered / VAP 2016                                 90.3   text
registered / VAP 2018                                102.2   text
communities with registered > VAP, 2016                  4   S text (count)
communities with registered > VAP, 2024                102   text (count)

================================================================================================
3. HOW PEOPLE VOTE (Table 1) AND WHO WAS OFFERED A SITE (Table S2)
================================================================================================
group               opened        fell through       
after                False  True         False  True 
Election Day          48.6   36.7         47.0   42.8
Early in person        1.2   11.9          1.3    2.1
By mail                4.4    6.0          4.8    8.1
Question               0.4    1.3          0.5    0.7
All ballots           54.7   55.9         53.6   53.8
Community-elections  186.0  174.0        143.0  136.0
early as share of all ballots, site open (%)          21.8   text
early as share of all ballots, before opening (%)         2.2   text

                                          opened  fell through  never offered
Communities                                 40.0          31.0           69.0
Voting-age population, mean                273.4         261.1          274.4
Registered voters, mean                    263.4         252.7          264.5
Miles to nearest hub, mean                  72.2          75.7           68.6
Turnout 2008-2014, all ballots / VAP (%)    54.9          53.7           53.0
Turnout 2018-2024, all ballots / VAP (%)    56.0          53.8           54.0
median miles to hub                                     62   text
mean voting-age population, all communities            271   text
mean drop used for ranking: opened                    -7.8   text; S2
mean drop used for ranking: fell through              -8.2   text; S2
offers fell through, reason: official                   16   S text (count)
offers fell through, reason: space                       9   S text (count)
offers fell through, reason: trainer                     2   S text (count)
offers fell through, reason: council                     4   S text (count)

================================================================================================
4. MAIN ESTIMATES (Table 2)
================================================================================================
TWFE, never had a site | row_reg                            -7.42  (0.88)  [ -9.15, -5.70]   Table 2 row 1
TWFE, never had a site | row_vap                            -7.87  (0.84)  [ -9.51, -6.22]   Table 2 row 1
TWFE, never had a site | all_reg                             1.30  (0.81)  [ -0.29,  2.89]   Table 2 row 1
TWFE, never had a site | all_vap                             0.73  (0.76)  [ -0.76,  2.23]   Table 2 row 1
CS, never had a site | row_reg                              -1.58  (1.13)  [ -3.79,  0.63]   Table 2 row 2
CS, never had a site | row_vap                              -2.54  (1.02)  [ -4.54, -0.54]   Table 2 row 2
CS, never had a site | all_reg                               7.88  (0.99)  [  5.94,  9.81]   Table 2 row 2
CS, never had a site | all_vap                               6.77  (0.87)  [  5.06,  8.48]   Table 2 row 2
CS, offers fell through | row_reg                           -6.90  (1.44)  [ -9.73, -4.07]   Table 2 row 3
CS, offers fell through | row_vap                           -7.71  (1.27)  [-10.20, -5.21]   Table 2 row 3
CS, offers fell through | all_reg                            1.91  (1.22)  [ -0.48,  4.31]   Table 2 row 3
CS, offers fell through | all_vap                            0.87  (1.08)  [ -1.25,  3.00]   Table 2 row 3  <-- HEADLINE
CS, offers fell through, no 2020 | row_reg                  -6.66  (1.49)  [ -9.58, -3.74]   Table 2 row 4
CS, offers fell through, no 2020 | row_vap                  -7.52  (1.35)  [-10.15, -4.88]   Table 2 row 4
CS, offers fell through, no 2020 | all_reg                   2.58  (1.33)  [ -0.01,  5.18]   Table 2 row 4
CS, offers fell through, no 2020 | all_vap                   1.58  (1.20)  [ -0.79,  3.94]   Table 2 row 4

component: Election Day                                     -7.62  (1.25)  [-10.06, -5.17]   Table 2 panel B
component: Election Day, no 2020                            -7.34  (1.33)  [ -9.96, -4.72]   S5; letter 2.6
component: early                                             9.80  (0.48)  [  8.86, 10.75]   Table 2 panel B
component: early, no 2020                                    8.98  (0.45)  [  8.11,  9.86]   S5; letter 2.6
component: mail                                             -1.89  (0.48)  [ -2.83, -0.94]   Table 2 panel B
component: mail, no 2020                                    -0.75  (0.47)  [ -1.67,  0.17]   S5; letter 2.6
component: question                                          0.58  (0.13)  [  0.31,  0.84]   Table 2 panel B
component: question, no 2020                                 0.69  (0.14)  [  0.41,  0.97]   S5; letter 2.6
permutation p, headline                               0.43   text; S5
p, headline (normal)                                  0.42   S5
smallest effect detectable, 80% power                  3.0   text

================================================================================================
5. WHY THE COMPARISON GROUP MATTERS (Table S3)
================================================================================================
base last, control never | all_vap                           6.77  (0.87)  [  5.06,  8.48]   S3; text
base last, control never | row_reg                          -1.58  (1.13)  [ -3.79,  0.63]   S3
base all, control never | all_vap                            0.61  (0.71)  [ -0.77,  2.00]   S3; text
base all, control never | row_reg                           -7.58  (0.87)  [ -9.28, -5.89]   S3
base three, control never | all_vap                         -1.75  (0.72)  [ -3.17, -0.33]   S3; text
base three, control never | row_reg                         -9.85  (0.88)  [-11.57, -8.13]   S3
base last, control fell | all_vap                            0.87  (1.08)  [ -1.25,  3.00]   S3; text
base last, control fell | row_reg                           -6.90  (1.44)  [ -9.73, -4.07]   S3
base all, control fell | all_vap                             1.15  (0.84)  [ -0.49,  2.80]   S3; text
base all, control fell | row_reg                            -6.80  (1.08)  [ -8.91, -4.68]   S3
base three, control fell | all_vap                           1.01  (0.85)  [ -0.66,  2.69]   S3; text
base three, control fell | row_reg                          -6.89  (1.09)  [ -9.02, -4.75]   S3

================================================================================================
6. EVENT STUDIES (Figure 2, Table S4)
================================================================================================

control = fell; reference is the last election before opening; leads -6 and -7 rest on four communities and are withheld
 e     b   se  nT  nC
-5 -2.19 1.82  18  13
-4  0.55 1.04  40  31
-3 -0.08 1.27  40  31
-2 -1.18 1.41  40  31
 0 -0.67 1.65  40  31
 1  2.21 1.73  40  31
 2  0.55 1.42  36  28
 3  1.92 1.73  36  28
 4  0.07 1.82  22  18
joint test of leads, chi2(4), fell                    2.12   text; S4
joint test of leads, p, fell                        0.7139   text; S4
simultaneous 95% critical value, fell                 2.67   S4

control = never; reference is the last election before opening; leads -6 and -7 rest on four communities and are withheld
 e    b   se  nT  nC
-5 3.87 1.20  18 100
-4 8.42 0.87  40 100
-3 9.20 0.97  40 100
-2 8.21 0.81  40 100
 0 5.09 1.32  40 100
 1 7.14 1.19  40 100
 2 7.24 1.31  36 100
 3 7.15 1.22  36 100
 4 7.77 1.49  22 100
joint test of leads, chi2(4), never                 234.87   text; S4
joint test of leads, p, never                       0.0000   text; S4
simultaneous 95% critical value, never                2.67   S4
pre-test: slope found with 50% power (pts/election)        0.64   S4
pre-test: slope found with 80% power (pts/election)        0.88   S4
implied bias of headline at 50%-power slope           1.78   S4; letter 2.4
implied bias of headline at 80%-power slope           2.43   S4
pre-test: power against drift hiding a 7.4-point loss      1.0000   S4

================================================================================================
7. FURTHER CHECKS ON THE HEADLINE (Table S5)
================================================================================================
all prior elections as base, no 2020                         1.43  (0.90)  [ -0.34,  3.20]   S5
weighted by voting-age population                            1.24  (0.92)  [ -0.56,  3.05]   S5
n offers put off or turned down locally                  7   S5 (count)
without offers put off or turned down locally                0.66  (1.21)  [ -1.72,  3.04]   S5
fixed effects, round x election                              1.25  (0.92)  [ -0.57,  3.06]   S5
... plus pre-opening covariates x election                   1.16  (0.85)  [ -0.50,  2.82]   S5; letter 2.3
... plus log registration (reviewer 2.3)                     1.26  (0.92)  [ -0.55,  3.06]   S5; letter 2.3
... plus log registration, pre-Election Day share            0.96  (1.26)  [ -1.52,  3.44]   S5; letter 2.3
effect of a site on pre-Election Day share                  14.19  (0.96)  [ 12.31, 16.06]   S5; letter 2.3
effect of a site on registered / VAP                        -1.95  (0.79)  [ -3.50, -0.40]   S5; letter 2.5
registered as denominator, all prior elections as base       2.23  (0.96)  [  0.35,  4.10]   text; S5; letter 2.5

BY OPENING YEAR. The 2022 openings (four communities) are pooled with 2018. The 2018 result is not
given alone, because 2022 could then be recovered from it and the overall estimate.
sites opened 2016 (22 v 18)                                  0.95  (1.27)  [ -1.54,  3.44]   S5; letter 1.3
sites opened 2018 or 2022 (18 v 13)                          0.74  (1.98)  [ -3.13,  4.62]   S5; letter 1.3

================================================================================================
8. FIGURE 1, PLOTTED VALUES
================================================================================================
Precinct row / registered
group  fell through  never offered  opened
year                                      
2008           56.6           54.1    57.3
2010           52.2           50.8    55.2
2012           54.8           52.5    56.4
2014           48.4           52.3    50.0
2016           51.5           55.0    48.0
2018           44.7           43.7    39.4
2020           38.0           38.8    33.3
2022           38.9           40.2    34.5
2024           42.9           42.8    37.0

All ballots / VAP
group  fell through  never offered  opened
year                                      
2008           57.2           54.9    57.2
2010           52.5           50.8    54.6
2012           55.6           53.4    57.0
2014           49.5           53.1    51.0
2016           53.2           57.1    54.0
2018           53.7           52.0    55.3
2020           57.5           58.8    58.4
2022           49.1           50.4    52.9
2024           54.9           54.8    57.2
```

## code/expected\_results/table\_1.csv

[Open the file](output/code/expected_results/table_1.csv) · CSV table, 1 KB

| group | opened | opened | fell through | fell through |
|---|---|---|---|---|
| after | False | True | False | True |
| Election Day | 48.63 | 36.71 | 47.02 | 42.83 |
| Early in person | 1.22 | 11.89 | 1.31 | 2.14 |
| By mail | 4.43 | 6.04 | 4.81 | 8.11 |
| Question | 0.4 | 1.29 | 0.47 | 0.68 |
| All ballots | 54.68 | 55.93 | 53.61 | 53.76 |
| Community-elections | 186.0 | 174.0 | 143.0 | 136.0 |

## code/expected\_results/table\_S1.csv

[Open the file](output/code/expected_results/table_S1.csv) · CSV table, 1 KB

| year | Precinct rows | Credited, Election Day | Early voting line | Credited, early | Absentee line | Credited, by mail | Question line | Credited, question | District totals | Credited, all | Credited / certified (%) | Ballots not in a precinct row (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2008 | 18652.0 | 18453 | 484.0 | 484 | 1919.0 | 1900 | 189.0 | 186 | 21244.0 | 21023 | 98.9597 | 12.2011 |
| 2010 | 17776.0 | 17596 | 438.0 | 435 | 1711.0 | 1697 | 132.0 | 132 | 20057.0 | 19860 | 99.0178 | 11.3726 |
| 2012 | 18398.0 | 18227 | 501.0 | 490 | 2025.0 | 2004 | 167.0 | 166 | 21091.0 | 20887 | 99.0328 | 12.7685 |
| 2014 | 17401.0 | 17257 | 456.0 | 453 | 1923.0 | 1902 | 174.0 | 172 | 19954.0 | 19784 | 99.148 | 12.7944 |
| 2016 | 17870.0 | 17696 | 1041.0 | 1033 | 2348.0 | 2325 | 244.0 | 244 | 21503.0 | 21298 | 99.0466 | 16.8953 |
| 2018 | 16853.0 | 16680 | 1536.0 | 1532 | 2344.0 | 2319 | 270.0 | 266 | 21003.0 | 20797 | 99.0192 | 19.7591 |
| 2020 | 14883.0 | 14736 | 2744.0 | 2716 | 5019.0 | 4975 | 563.0 | 556 | 23209.0 | 22983 | 99.0262 | 35.874 |
| 2022 | 15560.0 | 15413 | 1851.0 | 1833 | 2735.0 | 2708 | 318.0 | 311 | 20464.0 | 20265 | 99.0276 | 23.964 |
| 2024 | 16734.0 | 16558 | 2109.0 | 2088 | 3067.0 | 3040 | 393.0 | 388 | 22303.0 | 22074 | 98.9732 | 24.9697 |

## code/expected\_results/table\_S2.csv

[Open the file](output/code/expected_results/table_S2.csv) · CSV table, 1 KB

|   | opened | fell through | never offered |
|---|---|---|---|
| Communities | 40.0 | 31.0 | 69.0 |
| Voting-age population, mean | 273.43 | 261.13 | 274.44 |
| Registered voters, mean | 263.45 | 252.7 | 264.55 |
| Miles to nearest hub, mean | 72.2 | 75.74 | 68.55 |
| Turnout 2008-2014, all ballots / VAP (%) | 54.94 | 53.68 | 53.04 |
| Turnout 2018-2024, all ballots / VAP (%) | 55.95 | 53.8 | 54.03 |

## code/expected\_results/table\_S4\_fell.csv

[Open the file](output/code/expected_results/table_S4_fell.csv) · CSV table, 1 KB

| e | b | nT | nC | se |
|---|---|---|---|---|
| -5 | -2.189 | 18 | 13 | 1.816 |
| -4 | 0.547 | 40 | 31 | 1.038 |
| -3 | -0.08 | 40 | 31 | 1.272 |
| -2 | -1.182 | 40 | 31 | 1.41 |
| 0 | -0.669 | 40 | 31 | 1.648 |
| 1 | 2.212 | 40 | 31 | 1.733 |
| 2 | 0.546 | 36 | 28 | 1.415 |
| 3 | 1.916 | 36 | 28 | 1.729 |
| 4 | 0.066 | 22 | 18 | 1.819 |

## code/expected\_results/table\_S4\_never.csv

[Open the file](output/code/expected_results/table_S4_never.csv) · CSV table, 1 KB

| e | b | nT | nC | se |
|---|---|---|---|---|
| -5 | 3.87 | 18 | 100 | 1.199 |
| -4 | 8.418 | 40 | 100 | 0.866 |
| -3 | 9.201 | 40 | 100 | 0.968 |
| -2 | 8.213 | 40 | 100 | 0.81 |
| 0 | 5.091 | 40 | 100 | 1.316 |
| 1 | 7.138 | 40 | 100 | 1.189 |
| 2 | 7.237 | 36 | 100 | 1.311 |
| 3 | 7.155 | 36 | 100 | 1.216 |
| 4 | 7.766 | 22 | 100 | 1.493 |

## code/README.txt

[Open the file](output/code/README.txt) · text, 2 KB

```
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
```

## code/replicate.py

[Open the file](output/code/replicate.py) · Python code, 25 KB

```
"""
replicate.py    MS-26-0417 (revision)
Produces every number, table and figure in the manuscript, the online supplement and the
response letter.

    python replicate.py --data PATH_TO_DATA --out PATH_FOR_RESULTS

PATH_TO_DATA must hold these four files, which are NOT part of any deposit:
    community_panel_v3.csv  voter_history_by_community.csv
    site_roster_2015-2022.xlsx  sovc_district_summary.xlsx

Needs Python 3.10+, numpy, pandas, scipy, matplotlib, openpyxl. Runs in under a minute.

Disclosure rules: cell() stops the run if an estimate or a row of group means would rest on fewer
than five communities, and event_study() withholds any point that does. No community code is written to any output.
The four communities whose sites opened in 2022 are never reported alone, and no result is
printed from which theirs could be worked out by subtraction (see BY OPENING YEAR).
"""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("--data", default=".")
ap.add_argument("--out", default="results")
a = ap.parse_args()
D, OUT = Path(a.data), Path(a.out)
OUT.mkdir(parents=True, exist_ok=True)

LOG, R = [], {}
MIN_GROUP = 5
SEED = 417


def say(text=""):
    print(text)
    LOG.append(str(text))


def put(key, value, where, fmt="{:.2f}"):
    """Store a number, print it, and say where it is used."""
    R[key] = float(value)
    say(f"{key:<46s}{fmt.format(value):>12s}   {where}")


def cell(n):
    if n < MIN_GROUP:
        raise RuntimeError(f"Disclosure rule: group of {n} communities")
    return n


def head(t):
    say("\n" + "=" * 96 + f"\n{t}\n" + "=" * 96)


# =========================================================================================
# 1. LOAD, CHECK, MERGE
# =========================================================================================
YEARS = list(range(2008, 2025, 2))
FIRST = {2015: 2016, 2017: 2018, 2021: 2022}          # offer round -> first election served

panel = pd.read_csv(D / "community_panel_v3.csv")
hist = pd.read_csv(D / "voter_history_by_community.csv").rename(columns={"election_year": "year"})
roster = pd.read_excel(D / "site_roster_2015-2022.xlsx", sheet_name="Offers")
raw = pd.read_excel(D / "sovc_district_summary.xlsx", header=None)
top = raw.index[raw[0] == "Election"][0]
sovc = raw.loc[top + 1:].copy()
sovc.columns = ["election", "district", "line", "precincts", "ballots"]
sovc["year"] = pd.to_datetime(sovc["election"]).dt.year
sovc["line"] = sovc["line"].str.split(" - ").str[1]
sovc["ballots"] = sovc["ballots"].astype(int)

METHODS = ["voted_election_day", "voted_early_in_person", "voted_absentee_mail", "voted_question"]
hist["voted_all"] = hist[METHODS].sum(axis=1)

assert len(panel) == 140 * 9 and panel.notna().drop(columns="first_site_year").all().all()
assert not hist.duplicated(["community_id", "year"]).any()
df = panel.merge(hist.drop(columns="district"), on=["community_id", "year"], how="left", validate="1:1")
assert df["voted_all"].notna().all()

ro = roster.set_index("community_id")
df["round"] = df["community_id"].map(ro["round"])
df["group"] = np.where(df["round"].isna(), "never offered",
                       np.where(df["community_id"].map(ro["status"]) == "Opened", "opened", "fell through"))
assert (df["site"] == (df["year"] >= df["first_site_year"]).astype(int)).all()
assert ((df["group"] == "opened") == df["first_site_year"].notna()).all()

# Outcomes, in percent
df["row_reg"] = 100 * df["ballots"] / df["registered"]          # as submitted
df["row_vap"] = 100 * df["ballots"] / df["vap_est"]
df["all_reg"] = 100 * df["voted_all"] / df["registered"]
df["all_vap"] = 100 * df["voted_all"] / df["vap_est"]           # main outcome
df["ed_vap"] = 100 * df["voted_election_day"] / df["vap_est"]
df["early_vap"] = 100 * df["voted_early_in_person"] / df["vap_est"]
df["mail_vap"] = 100 * df["voted_absentee_mail"] / df["vap_est"]
df["q_vap"] = 100 * df["voted_question"] / df["vap_est"]
df["reg_vap"] = 100 * df["registered"] / df["vap_est"]

head("1. DATA CHECKS")
first = df.drop_duplicates("community_id").set_index("community_id")
G, RND = first["group"], first["round"]
for k in ["opened", "fell through", "never offered"]:
    put(f"n communities: {k}", (G == k).sum(), "text; Table 1; S2", "{:.0f}")
for r, g in FIRST.items():
    put(f"n opened for {g}", ((RND == r) & (G == "opened")).sum(), "text (counts only)", "{:.0f}")
    put(f"n offers fell through, round {r}", ((RND == r) & (G == "fell through")).sum(), "text (counts only)", "{:.0f}")

# The precinct rows hold Election Day ballots only; everything else is on district lines.
p = sovc.pivot_table(index=["year", "district"], columns="line", values="ballots")
assert (p["Precinct rows, subtotal"] == panel.groupby(["year", "district"])["ballots"].sum()).all()
assert (p[["Precinct rows, subtotal", "Absentee", "Early voting", "Question"]].sum(axis=1) == p["District total"]).all()
y = p.groupby("year").sum()
h = hist.groupby("year")[METHODS + ["voted_all"]].sum()
s2 = pd.DataFrame({
    "Precinct rows": y["Precinct rows, subtotal"], "Credited, Election Day": h["voted_election_day"],
    "Early voting line": y["Early voting"], "Credited, early": h["voted_early_in_person"],
    "Absentee line": y["Absentee"], "Credited, by mail": h["voted_absentee_mail"],
    "Question line": y["Question"], "Credited, question": h["voted_question"],
    "District totals": y["District total"], "Credited, all": h["voted_all"],
    "Credited / certified (%)": 100 * h["voted_all"] / y["District total"],
    "Ballots not in a precinct row (%)": 100 * (1 - y["Precinct rows, subtotal"] / y["District total"])})
say("\nTable S1. Certified counts and voter-file counts, four districts (incl. six by-mail precincts)")
say(s2.round(1).T.to_string())
s2.round(4).to_csv(OUT / "table_S1.csv")
dc = 100 * hist.groupby(["year", "district"])["voted_all"].sum() / p["District total"]
put("coverage, lowest district-year (%)", dc.min(), "S text", "{:.1f}")
put("coverage, highest district-year (%)", dc.max(), "S text", "{:.1f}")
put("ballots outside precinct rows, 2008-14 (%)", 100 * (1 - y.loc[:2014, "Precinct rows, subtotal"].sum() / y.loc[:2014, "District total"].sum()), "text", "{:.1f}")
put("ballots outside precinct rows, 2018-24 (%)", 100 * (1 - y.loc[2018:, "Precinct rows, subtotal"].sum() / y.loc[2018:, "District total"].sum()), "text", "{:.1f}")
put("ballots outside precinct rows, 2020 (%)", s2.loc[2020, "Ballots not in a precinct row (%)"], "text", "{:.1f}")
for k, lab in [("opened", "site open"), ("never", "no site open")]:
    m = (df["site"] == 1) if k == "opened" else (df["site"] == 0)
    put(f"Election Day credit / precinct row, {lab} (%)", 100 * df.loc[m, "voted_election_day"].sum() / df.loc[m, "ballots"].sum(), "S text", "{:.1f}")

# The offer rule, rebuilt from the voter file.
W = df.pivot(index="community_id", columns="year", values="all_vap")
for r in FIRST:
    L = r - 1
    drop = W[L] - W[[L - 6, L - 4, L - 2]].mean(axis=1)
    earlier = set(roster.loc[roster["round"] < r, "community_id"])
    order = drop[~drop.index.isin(earlier)].sort_values().index
    got = list(roster.loc[roster["round"] == r, "community_id"])
    assert list(order[:len(got)]) == got
say("Offer rule reproduced from the voter file: all 71 offers, in rank order, in all three rounds.")

# =========================================================================================
# 2. ESTIMATORS
# =========================================================================================


def did(outcome, control="fell", base="last", drop=(), rounds=tuple(FIRST), exclude=(), weight=None, leads=False):
    """Group-time effects of Callaway and Sant'Anna (2021), no covariates, with influence functions.

    control  'never'  every community that never had a site (the software default)
             'fell'   communities offered a site in the same round whose offer fell through
    base     'last'   last general election before opening (the software default)
             'all'    mean of all elections before opening
             'three'  mean of the three elections before the last one
    Standard errors cluster by community; each arm's variance uses n - 1.
    """
    w = df.pivot(index="community_id", columns="year", values=outcome)
    ids, yrs = w.index, [t for t in YEARS if t not in drop]
    g_, r_ = G.reindex(ids), RND.reindex(ids)
    keep = ~ids.isin(exclude)
    rows, IF = [], []
    for r in rounds:
        g = FIRST[r]
        T = ((r_ == r) & (g_ == "opened")).values & keep
        C = {"never": g_ != "opened", "fell": (r_ == r) & (g_ == "fell through")}[control].values & keep
        pre = [t for t in yrs if t < g]
        b = {"last": pre[-1:], "all": pre, "three": pre[-4:-1]}[base]
        ww = np.ones(len(ids)) if weight is None else df[df["year"] == pre[-1]].set_index("community_id")[weight].reindex(ids).values
        for t in yrs:
            if not leads and t < g:
                continue
            d = (w[t] - w[b].mean(axis=1)).values
            f, est = np.zeros(len(ids)), 0.0
            for arm, sign in [(T, 1), (C, -1)]:
                v = ww[arm] / ww[arm].sum()
                mu = v @ d[arm]
                f[arm] += sign * v * (d[arm] - mu) * np.sqrt(arm.sum() / (arm.sum() - 1))
                est += sign * mu
            rows.append((g, t, (t - g) // 2, est, T.sum(), C.sum()))
            IF.append(f)
    return pd.DataFrame(rows, columns=["g", "t", "e", "att", "nT", "nC"]), np.array(IF)


def overall(outcome, **kw):
    """Average effect over all community-elections with a site open ('simple' aggregation)."""
    tab, IF = did(outcome, **kw)
    cell(tab.drop_duplicates("g")["nT"].sum())
    if kw.get("control", "fell") == "fell":
        cell(tab.drop_duplicates("g")["nC"].sum())
    v = (tab["nT"] / tab["nT"].sum()).values
    b, se = v @ tab["att"], np.sqrt(((v @ IF) ** 2).sum())
    return b, se


def event_study(outcome, control):
    tab, IF = did(outcome, control=control, leads=True)
    out, F = [], []
    for e, s in tab.groupby("e"):
        nT = s["nT"].sum()
        nC = s["nC"].sum() if control == "fell" else s["nC"].max()
        if e == -1 or nT < MIN_GROUP or nC < MIN_GROUP:
            continue
        v = (s["nT"] / nT).values
        out.append((e, v @ s["att"], nT, nC))
        F.append(v @ IF[s.index])
    es, F = pd.DataFrame(out, columns=["e", "b", "nT", "nC"]), np.array(F)
    V = F @ F.T
    es["se"] = np.sqrt(np.diag(V))
    rng = np.random.default_rng(SEED)                     # sup-t band, multiplier bootstrap
    draws = rng.choice([-1.0, 1.0], size=(9999, F.shape[1])) @ F.T
    es.attrs["crit"] = np.quantile(np.abs(draws / es["se"].values).max(axis=1), 0.95)
    L = (es["e"] < -1).values
    es.attrs["V"], es.attrs["leads"] = V[np.ix_(L, L)], es.loc[L, "b"].values
    x = es.attrs["leads"] @ np.linalg.solve(es.attrs["V"], es.attrs["leads"])
    es.attrs["wald"], es.attrs["k"], es.attrs["p"] = x, L.sum(), stats.chi2.sf(x, L.sum())
    return es


def ols(outcome, data, fe, x=("site",), weight=None, cluster=True):
    """Least squares with fixed effects. Clustered by community, or HC1 as first submitted."""
    cols = [pd.get_dummies(data[f].astype(str), dtype=float).values for f in fe]
    X = np.column_stack([data[list(x)].values.astype(float)] + cols)
    yv = data[outcome].values.astype(float)
    sw = np.ones(len(data)) if weight is None else np.sqrt(data[weight].values.astype(float))
    X, yv = X * sw[:, None], yv * sw
    inv = np.linalg.pinv(X.T @ X)
    b = inv @ X.T @ yv
    u, n, k = yv - X @ b, len(yv), np.linalg.matrix_rank(X)
    if cluster:
        S = pd.DataFrame(X * u[:, None]).groupby(data["community_id"].values).sum().values
        m = len(S)
        V = inv @ (S.T @ S) @ inv * m / (m - 1) * (n - 1) / (n - k)
    else:
        V = inv @ ((X * u[:, None]).T @ (X * u[:, None])) @ inv * n / (n - k)
    return b[0], np.sqrt(V[0, 0])


def report(key, est, where):
    b, se = est
    R[key + "|b"], R[key + "|se"], R[key + "|lo"], R[key + "|hi"] = map(float, (b, se, b - 1.96 * se, b + 1.96 * se))
    say(f"{key:<58s}{b:7.2f}  ({se:.2f})  [{b - 1.96 * se:6.2f}, {b + 1.96 * se:5.2f}]   {where}")


# =========================================================================================
# 3. THE SUBMITTED RESULT, REPRODUCED
# =========================================================================================
head("2. THE RESULT AS FIRST SUBMITTED")
FE = ["community_id", "year"]
report("submitted (1) baseline, HC1", ols("turnout", df, FE, cluster=False), "letter; Table 2")
report("submitted (2) without 2020, HC1", ols("turnout", df[df.year != 2020], FE, cluster=False), "check")
report("submitted (3) weighted by registered, HC1", ols("turnout", df, FE, weight="registered", cluster=False), "check")
report("submitted (1), clustered by community", ols("turnout", df, FE), "Table 2; letter 2.2")

early, late = df["year"] <= 2016, df["year"] > 2016
for v, lab in [("row_reg", "precinct row / registered"), ("row_vap", "precinct row / VAP"), ("all_reg", "all ballots / registered"), ("all_vap", "all ballots / VAP"), ("reg_vap", "registered / VAP")]:
    put(f"mean 2008-16: {lab}", df.loc[early, v].mean(), "text; letter 1.4", "{:.1f}")
    put(f"mean 2018-24: {lab}", df.loc[late, v].mean(), "text; letter 1.4", "{:.1f}")
put("registered / VAP 2016", df.loc[df.year == 2016, "reg_vap"].mean(), "text", "{:.1f}")
put("registered / VAP 2018", df.loc[df.year == 2018, "reg_vap"].mean(), "text", "{:.1f}")
put("communities with registered > VAP, 2016", (df.registered > df.vap_est)[df.year == 2016].sum(), "S text (count)", "{:.0f}")
put("communities with registered > VAP, 2024", (df.registered > df.vap_est)[df.year == 2024].sum(), "text (count)", "{:.0f}")

# =========================================================================================
# 4. TABLES
# =========================================================================================
head("3. HOW PEOPLE VOTE (Table 1) AND WHO WAS OFFERED A SITE (Table S2)")
off = df[df["group"] != "never offered"].copy()
off["after"] = off["year"] >= off["round"].map(FIRST)
rows = {"ed_vap": "Election Day", "early_vap": "Early in person", "mail_vap": "By mail", "q_vap": "Question", "all_vap": "All ballots"}
t1 = off.groupby(["group", "after"])[list(rows)].mean().T.rename(index=rows)[[("opened", False), ("opened", True), ("fell through", False), ("fell through", True)]]
t1.loc["Community-elections"] = [int(((off.group == g) & (off.after == f)).sum()) for g, f in t1.columns]
say(t1.round(1).to_string())
t1.round(2).to_csv(OUT / "table_1.csv")
for c in t1.columns:
    for i in t1.index:
        R[f"T1|{c[0]}|{c[1]}|{i}"] = float(t1.loc[i, c])
o1 = off[(off.group == "opened") & off.after]
put("early as share of all ballots, site open (%)", 100 * o1["voted_early_in_person"].sum() / o1["voted_all"].sum(), "text", "{:.1f}")
o0 = off[(off.group == "opened") & ~off.after]
put("early as share of all ballots, before opening (%)", 100 * o0["voted_early_in_person"].sum() / o0["voted_all"].sum(), "text", "{:.1f}")

s1 = {}
for k in ["opened", "fell through", "never offered"]:
    m = df.group == k
    cell(df.loc[m, "community_id"].nunique())
    s1[k] = {"Communities": df.loc[m, "community_id"].nunique(),
             "Voting-age population, mean": df.loc[m, "vap_est"].mean(),
             "Registered voters, mean": df.loc[m, "registered"].mean(),
             "Miles to nearest hub, mean": df.loc[m, "hub_miles"].mean(),
             "Turnout 2008-2014, all ballots / VAP (%)": df.loc[m & (df.year <= 2014), "all_vap"].mean(),
             "Turnout 2018-2024, all ballots / VAP (%)": df.loc[m & (df.year >= 2018), "all_vap"].mean()}
s1 = pd.DataFrame(s1)
say("\n" + s1.round(1).to_string())
s1.round(2).to_csv(OUT / "table_S2.csv")
for c in s1:
    for i in s1.index:
        R[f"S1|{c}|{i}"] = float(s1.loc[i, c])
put("median miles to hub", first["hub_miles"].median(), "text", "{:.0f}")
put("mean voting-age population, all communities", df["vap_est"].mean(), "text", "{:.0f}")
for k in ["opened", "fell through"]:
    s = roster[roster.status == ("Opened" if k == "opened" else "Did not open")]
    put(f"mean drop used for ranking: {k}", s["change_pts"].mean(), "text; S2", "{:.1f}")
s = {"official": "official|Official|applicant", "space": "declined to host|lost heat|Phone line", "trainer": "Trainer", "council": "Council"}
fell = roster[roster.status == "Did not open"]
tot = 0
for k, pat in s.items():
    n = fell["note"].str.contains(pat).sum()
    tot += n
    put(f"offers fell through, reason: {k}", n, "S text (count)", "{:.0f}")
assert tot == len(fell)

head("4. MAIN ESTIMATES (Table 2)")
OUTC = {"row_reg": "Precinct row / registered", "row_vap": "Precinct row / VAP", "all_reg": "All ballots / registered", "all_vap": "All ballots / VAP"}
for v, lab in OUTC.items():
    report(f"TWFE, never had a site | {v}", ols(v, df, FE), "Table 2 row 1")
for v in OUTC:
    report(f"CS, never had a site | {v}", overall(v, control="never"), "Table 2 row 2")
for v in OUTC:
    report(f"CS, offers fell through | {v}", overall(v), "Table 2 row 3" + ("  <-- HEADLINE" if v == "all_vap" else ""))
for v in OUTC:
    report(f"CS, offers fell through, no 2020 | {v}", overall(v, drop=(2020,)), "Table 2 row 4")
say()
for v, lab in [("ed_vap", "Election Day"), ("early_vap", "early"), ("mail_vap", "mail"), ("q_vap", "question")]:
    report(f"component: {lab}", overall(v), "Table 2 panel B")
    report(f"component: {lab}, no 2020", overall(v, drop=(2020,)), "S5; letter 2.6")

# Permutation test: shuffle 'opened' among the communities offered a site in the same round.
w = df.pivot(index="community_id", columns="year", values="all_vap")
rng = np.random.default_rng(SEED)
blocks = []
for r, g in FIRST.items():
    ids = RND.index[RND == r]
    post = [t for t in YEARS if t >= g]
    blocks.append(((w.loc[ids, post].sub(w.loc[ids, g - 2], axis=0)).sum(axis=1).values, (G.loc[ids] == "opened").values, len(post)))
den = sum(o.sum() * n for _, o, n in blocks)
stat = lambda perm: sum(o.sum() * (d[q].mean() - d[~q].mean()) for (d, o, n), q in zip(blocks, perm)) / den
obs = stat([o for _, o, _ in blocks])
assert abs(obs - R["CS, offers fell through | all_vap|b"]) < 1e-8
sim = np.array([stat([rng.permutation(o) for _, o, _ in blocks]) for _ in range(9999)])
put("permutation p, headline", (1 + (np.abs(sim) >= abs(obs)).sum()) / 10000, "text; S5")
put("p, headline (normal)", 2 * stats.norm.sf(abs(obs / R["CS, offers fell through | all_vap|se"])), "S5")
put("smallest effect detectable, 80% power", 2.8 * R["CS, offers fell through | all_vap|se"], "text", "{:.1f}")

head("5. WHY THE COMPARISON GROUP MATTERS (Table S3)")
for c in ["never", "fell"]:
    for b in ["last", "all", "three"]:
        report(f"base {b}, control {c} | all_vap", overall("all_vap", control=c, base=b), "S3; text")
        report(f"base {b}, control {c} | row_reg", overall("row_reg", control=c, base=b), "S3")

head("6. EVENT STUDIES (Figure 2, Table S4)")
ES = {}
for c in ["fell", "never"]:
    es = event_study("all_vap", c)
    ES[c] = es
    say(f"\ncontrol = {c}; reference is the last election before opening; leads -6 and -7 rest on four communities and are withheld")
    say(es[["e", "b", "se", "nT", "nC"]].round(2).to_string(index=False))
    put(f"joint test of leads, chi2({es.attrs['k']}), {c}", es.attrs["wald"], "text; S4")
    put(f"joint test of leads, p, {c}", es.attrs["p"], "text; S4", "{:.4f}")
    put(f"simultaneous 95% critical value, {c}", es.attrs["crit"], "S4")
    es.round(3).to_csv(OUT / f"table_S4_{c}.csv", index=False)
    for _, r in es.iterrows():
        for q in ["b", "se", "nT", "nC"]:
            R[f"ES|{c}|{int(r.e)}|{q}"] = float(r[q])
# what the pre-test could miss: a steady divergence of gamma points per election
es = ES["fell"]

… (the rest is in the original file)
```

## Cover\_note\_to\_Ruth.docx

[Open the file](output/Cover_note_to_Ruth.docx) · Word document, 39 KB

To: Ruth Pena From: Keisha Richards For: Ruth and Vikram (both on Schedule A; not for wider sharing)

**The seven-point finding is wrong, and the revision withdraws it.** With every ballot counted and a fair comparison group, the effect of a site on turnout is 0.9 points (95% interval −1.3 to 3.0). The sites changed when people voted. We see little sign that they changed how many did.

**What went wrong.** (1) Our turnout came from precinct rows, which hold Election Day ballots only. Early ballots sit on a district line, so each one looked like a lost voter. Elijah’s file counts them. (2) We said site timing was unrelated to turnout. The roster shows that offers went first to communities whose turnout had just dropped. I now compare the 40 sites with the 31 offers that fell through. The 13-point rural decline goes too: it was the missing ballots plus automatic registration.

**Reviewer 1’s version.** Vikram, I know you liked it, but the evidence for it is gone, so I declined 1.1, 1.2, and 1.5 and cut the passage he or she praises in 1.4. I also did not use Reviewer 2’s default comparison group as the headline. It gives a gain of 6.8 points, which is mostly rebound. Regina leaned towards Reviewer 1, and the letter tells her plainly what changed.

**30 October is not possible unless Elijah agrees.** All the results are new, so the data agreement requires the Consortium to have the full text 45 days before we submit. If it reaches him by **Friday 16 October**, the 45 days end on Monday 30 November, the journal’s due date. The spring review took 50 days, so I would also ask for an extension. It must be requested by 16 November and can run to 29 January.

**What I need**

| **Who**      | **What**                                                                                                                                                                                                                                                                                                            | **By**                             |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| Ruth         | Ask Vincent to drop the line (wording below).                                                                                                                                                                                                                                                                       | Now; he speaks Thu 22 Oct          |
| Ruth, Vikram | Agree to the new finding, title, and refusals in the letter. Wording can change during the review; a new result restarts the 45 days.                                                                                                                                                                               | Thu 15 Oct                         |
| Ruth         | Send Elijah the manuscript, supplement, letter, and results log. Ask whether he will agree in writing to a shorter review, and whether we may describe the offer rule, which comes from his roster.                                                                                                                 | Fri 16 Oct                         |
| Ruth         | Ask Susan Scott for the 60-day extension (production@slequarterly.org).                                                                                                                                                                                                                                             | Fri 16 Oct; latest 16 Nov          |
| Sven         | Rerun the code on the College server before and after the move and compare the logs. Data files stay off the Dataverse.                                                                                                                                                                                             | Before Sat 24 Oct, and again after |
| Aisha        | Confirm with the Division that precinct rows exclude early, absentee, and question ballots in all nine elections, and correct the codebook. Check two facts I added from general knowledge: automatic registration through the PFD began in 2017, and many jurisdictions report early ballots apart from precincts. | Fri 23 Oct                         |

**For Vincent:** “Please take out the line about early-voting sites cutting turnout by seven points. We no longer stand behind it. The revised paper has to go through our data partner’s review, and I can’t share findings until that closes, so please don’t replace it with another figure.” He is not on Schedule A, so the new number cannot go to him yet, even informally.

**Also in the letter:** the data-deposit exemption, which the journal will not consider after acceptance. Sites opened in 2022 (four) are never reported alone, and no community is named. Reviewer 3’s request for quotations is declined because we have no interviews.

## MS-26-0417\_R1\_manuscript.docx

[Open the file](output/MS-26-0417_R1_manuscript.docx) · Word document, 296 KB

#### Abstract

Early voting may raise turnout by lowering its cost, or reduce it by thinning out Election Day. We study 40 remote Alaska communities where early in-person sites opened between 2016 and 2022. Precinct returns suggest that the sites cut turnout by seven percentage points. They did not. Those returns leave out early ballots, so a site moves votes out of the count. We count voters by every method and compare these communities with 31 that were offered a site in the same rounds but did not get one. Turnout changed by 0.9 points (95 percent interval −1.3 to 3.0). Early voting rose by 9.8 points and Election Day voting fell by 7.6. The sites changed when people voted, with little sign that they changed how many did. Studies of convenience voting should check where ballots are counted and how places were chosen.

*Keywords:* early voting; voter turnout; rural politics; Alaska; election administration

#### Introduction

If voting costs less, more people should do it (Riker and Ordeshook 1968). Early voting was built on that reasoning, and the evidence has been unkind to it. Reviews found small effects at best (Gronke et al. 2008), concentrated among people already inclined to vote (Berinsky 2005). Burden et al. (2014) found that early voting adopted on its own was associated with *lower* turnout across the American states, and argued that it drains Election Day of its power to mobilize. Work on early-voting days in Ohio finds modest gains (Kaplan and Yuan 2020).

Small communities off the road system are a hard test for both sides. The cost of voting early without a local site can be a flight to a hub town, so a site should help. Voting may also be partly a social act, done because others are watching (Gerber, Green, and Larimer 2008), so spreading it over two weeks should hurt most where everyone knows everyone.

This note reports one result. Early-voting sites in 40 Alaska communities changed when people voted, and we find little sign that they changed how many voted. The estimated effect on turnout is 0.9 percentage points, with a 95 percent interval of −1.3 to 3.0.

The setting matters elsewhere because it is easy to get this wrong, in either direction, by steps that are common practice. Precinct returns here show a loss of about seven points, because early ballots are counted on a district line and vanish from the precinct’s row. Counting every voter and comparing against all communities without a site shows a *gain* of about seven points, because sites were offered where turnout had just dropped and turnout recovers after a drop. Neither problem is peculiar to Alaska. Many jurisdictions count early and mailed ballots centrally and report them apart from precinct totals, and many programs go first to places that have just had a bad year. Anyone studying a convenience reform with precinct returns, or a program aimed at low turnout, faces one trap or the other.

#### Village voting and the early-voting sites

Outside Alaska’s larger towns, most communities are a precinct of their own with one polling place, run by the state Division of Elections. Any registered voter may vote early or absentee in person in the fifteen days before an election. Until recently that meant reaching a Division office or designated official, usually in a hub town that most villages reach only by air, river, or snowmachine. The median community in our data is 62 miles from its hub. Research on Native American voting has long treated participation as a question of access and of law more than of motivation (McCool, Olson, and Robinson 2007; Schroedel and Hart 2015). We follow it in asking what the voting system offered these communities and what its records show.

From 2016 a partnership of state and tribal organizations opened sites in the villages: a trained local official, a lockable ballot bag, and a table in a school or public office, on posted days in the two weeks before the election. The partnership made offers in three rounds, in 2015, 2017, and 2021. In each it ranked communities by how far turnout in the latest general election had fallen below their own average over the three before it, and went down the list until that round’s money was committed. It made 71 offers. An offer became a site only if a local official was recruited and trained and had somewhere to work before the next general election. Forty did: 22 for 2016, 14 for 2018, and four for 2022. All have stayed open. Thirty-one fell through, usually for want of an official or a room, and were not renewed.

#### Counting ballots

Our panel covers 140 communities in four districts over the nine general elections from 2008 to 2024, or 1,260 observations with no gaps. Six permanent by-mail precincts are left out because they have no polling place. Under our data agreement communities cannot be named, districts are masked, and no result is given for fewer than five communities.

The natural measure of turnout is ballots in the community’s row of the Statement of Votes Cast over registered voters. Both halves mislead. The precinct row holds only ballots cast at the polling place on Election Day. Early, mailed, and question ballots are reported on district lines. They were 12 percent of all ballots in these districts from 2008 to 2014 and 26 percent from 2018 to 2024. When a site opens and a voter uses it, her ballot leaves the village’s row. The denominator moved as well. After Alaska began registering residents automatically through Permanent Fund Dividend applications in 2017, registration in our communities went from 90 percent of estimated voting-age population in 2016 to 102 percent in 2018. By 2024 registered voters outnumbered voting-age residents in 102 of the 140 communities.

We therefore use a file built from the statewide voter lists bought after each election. It counts the registered voters credited with voting in each community by Election Day, early in-person, mail, and question ballot, wherever the ballot was cast. Its totals are 99 percent of the certified district totals in every election. Our outcome is all voters, by any method, as a percentage of voting-age population, the closest we can come to the eligible population that McDonald and Popkin (2001) recommend.

Table 1 shows how people vote. Before a site opened, almost everyone voted on Election Day. With a site open, 22 percent of voters voted early.

Figure 1 shows what the choice of measure does. On precinct-row ballots over registration, average turnout in all 140 communities falls by 13 points between 2008–2016 and 2018–2024, and falls furthest where sites opened. On all ballots over voting-age population, it was 54.0 percent in the earlier period and 54.5 percent in the later one. These communities are not voting less. More of their votes are recorded somewhere else, against a longer list of names.

**Table 1. How people vote, before and after a site opened or would have opened**

| **Percentage of voting-age population** | **Site opened (40): before** | **Site opened (40): after** | **Offer fell through (31): before** | **Offer fell through (31): after** |
|-----------------------------------------|------------------------------|-----------------------------|-------------------------------------|------------------------------------|
| Election Day                            | 48.6                         | 36.7                        | 47.0                                | 42.8                               |
| Early in person                         | 1.2                          | 11.9                        | 1.3                                 | 2.1                                |
| By mail                                 | 4.4                          | 6.0                         | 4.8                                 | 8.1                                |
| Question                                | 0.4                          | 1.3                         | 0.5                                 | 0.7                                |
| **All ballots**                         | **54.7**                     | **55.9**                    | **53.6**                            | **53.8**                           |
| Community-elections                     | 186                          | 174                         | 143                                 | 136                                |

*Note:* Means over community-elections, 2008–2024. “After” begins with the first general election that round of offers was meant to serve. Parts may not sum to totals because of rounding.

**Figure 1. Mean turnout by election, two measures**

(picture: Two line charts of mean turnout by general election, 2008 to 2024, for communities where a site opened, was offered but did not open, or was never offered. On the precinct-row measure all three fall after 2016 and site communities fall furthest. On the all-ballots measure none declines and the groups stay close.)

*Note:* Panel A is the measure available from published precinct returns. Panel B counts voters credited with voting by any method. Numbers of communities in parentheses.

#### Design

The offer rule decides who can be compared with whom. Communities were chosen because their last election was unusually low, so part of what followed would have happened anyway. Setting them against every community without a site credits the rebound to the site. The communities whose offers fell through are the better comparison. They were picked by the same rule, in the same round, after the same kind of drop (an average of 8.2 points, against 7.8 where sites opened).

We use the group-time estimator of Callaway and Sant’Anna (2021), which avoids the weighting problems of two-way fixed effects when adoption is staggered (Goodman-Bacon 2021). For each round we take the change in turnout from the last election before opening to each later election, in communities where a site opened, minus the same change where the offer fell through. We average these over all 174 community-elections with a site open. Standard errors are clustered by community (Bertrand, Duflo, and Mullainathan 2004). The assumption is that, without sites, the two sets of communities in a round would have changed alike.

#### Results

Table 2 moves from the misleading answer to the better one. On the precinct measure, two-way fixed effects give −7.4 points, and the group-time estimate against offers that fell through gives −6.9. (Against all communities without a site it is −1.6, but only because the rebound hides most of the missing ballots.) Count all ballots, and the loss disappears. Compared with every community that never had a site, the group-time estimate becomes a gain of 6.8 points. That is the rebound. Compared with offers that fell through, it is 0.9 points, with a standard error of 1.1.

Panel B of the table shows where the ballots went. A site raised early in-person voting by 9.8 points of voting-age population. Election Day voting fell by 7.6 and mail voting by 1.9. Election Day losses are the whole of what precinct returns see.

How firm is the main estimate? Its interval excludes a loss larger than about 1.3 points and a gain larger than about 3. If opened and failed offers are shuffled within rounds, 43 percent of shuffles give an estimate at least this large. Leaving out 2020, when 36 percent of ballots were cast outside the precinct row, gives 1.6 (1.2). Using the average of all earlier elections as the base gives 1.2 (0.8). Effects are similar for the 22 sites opened for 2016 (0.9, standard error 1.3) and the 18 opened later (0.7, 2.0). Registration as the denominator gives a larger figure, 1.9 (1.2), because registration grew somewhat less where sites opened. With the average of earlier elections as the base it is 2.2 (1.0) and its interval excludes zero. Adjusting for population, registration rate, and distance to the hub, all measured before opening, leaves the result at 1.2 (0.8). No overall estimate that counts all ballots and uses the failed offers is a loss, and over voting-age population none can be told from zero.

**Table 2. Effect of an early-voting site (percentage points)**

| **A. Turnout**                                            | **Precinct row / registered** | **Precinct row / voting-age pop.** | **All ballots / registered** | **All ballots / voting-age pop.** |
|-----------------------------------------------------------|-------------------------------|------------------------------------|------------------------------|-----------------------------------|
| *Compared with all 100 communities that never had a site* |                               |                                    |                              |                                   |
| Two-way fixed effects                                     | −7.42                         | −7.87                              | 1.30                         | 0.73                              |
|                                                           | (0.88)                        | (0.84)                             | (0.81)                       | (0.76)                            |
| Group-time                                                | −1.58                         | −2.54                              | 7.88                         | 6.77                              |
|                                                           | (1.13)                        | (1.02)                             | (0.99)                       | (0.87)                            |
| *Compared with 31 offers that fell through, same round*   |                               |                                    |                              |                                   |
| Group-time (main estimate in bold)                        | −6.90                         | −7.71                              | 1.91                         | **0.87**                          |
|                                                           | (1.44)                        | (1.27)                             | (1.22)                       | **(1.08)**                        |
| Group-time, without 2020                                  | −6.66                         | −7.52                              | 2.58                         | 1.58                              |
|                                                           | (1.49)                        | (1.35)                             | (1.33)                       | (1.20)                            |
| **B. By method, all over voting-age pop.**                | **Election Day**              | **Early in person**                | **By mail**                  | **Question**                      |
| Group-time, same 31 offers                                | −7.62                         | 9.80                               | −1.89                        | 0.58                              |
|                                                           | (1.25)                        | (0.48)                             | (0.48)                       | (0.13)                            |
| Without 2020                                              | −7.34                         | 8.98                               | −0.75                        | 0.69                              |
|                                                           | (1.33)                        | (0.45)                             | (0.47)                       | (0.14)                            |

*Note:* Standard errors in parentheses, clustered by community. Group-time estimates follow Callaway and Sant’Anna (2021), with the last election before opening as the base, averaged over community-elections with a site open. Panel A uses 140 communities in the first block and 71 in the second.

**Figure 2. Turnout before and after a site opened, by comparison group**

(picture: Two event-study plots. Against offers that fell through, estimates before and after opening are scattered around zero. Against every community that never had a site, estimates are about four to nine points above zero both before and after the election just before opening.)

*Note:* All ballots over voting-age population, with 95 percent confidence intervals. The open circle is the base, the last general election before opening. The fifth election before opening covers 18 site communities, the second and third after opening 36, the fourth 22, and the rest 40. Earlier elections rest on four communities and are withheld under the data agreement.

Figure 2 shows why the comparison group matters. In Panel B, site communities stand well above the base election both before and after opening. The base is a dip, and the “effect” is the climb out of it. A joint test rejects equal earlier trends (*p* \< 0.001). In Panel A, where both groups share the dip, the earlier differences are small and jointly indistinguishable from zero (*p* = 0.71). Passing such a test is weak evidence, since it can miss trends large enough to matter (Roth 2022), and the supplement shows how large. Our case rests more on how the offers were made than on the test.

#### Discussion

Village early-voting sites did what they were built to do. People used them. About one voter in five now votes early where a site is open, and the early ballots are nearly matched by falls in Election Day and mail voting. What we do not find is the fall in turnout that the precinct returns seem to show, or clear evidence of a rise.

This does not overturn the argument of Burden et al. (2014), which concerns whole states and the campaigns in them. It does show that their pattern does not appear in a place where Election Day might be thought to matter most. A social cost may exist and be offset by votes that sites make possible. We observe neither, and with no evidence on what happens at the polling place we leave the mechanism open. The result fits best with research that finds effects of convenience voting to be small (Gronke et al. 2008; Thompson et al. 2020), though other changes in the cost of reaching the polls have moved turnout (Brady and McNulty 2011; Cantoni 2020).

Three limits matter. Offers did not fall through at random. A community able to find an official may differ from one that was not, though the two groups had similar turnout before, and leaving out the seven communities where the offer was put off or turned down locally changes little (supplement). The estimates are too imprecise to rule out a gain of two or three points or a loss of one. And the data are counts for communities, so we cannot say which voters moved. Our communities are small, remote, and mostly Alaska Native, and other places may differ.

For policy, turnout gives no reason to close these sites, and no proof that they raise it. Their value should be judged also on what they spare voters who would otherwise travel, wait on the mail, or hope to be home on a Tuesday in November. For research, the lesson is to ask two questions before estimating anything: where does this ballot get counted, and why did this place get the program? Here a wrong answer to either one was worth about seven points.

#### Data availability statement

The community-level data belong to member Tribes of a tribal data consortium (name withheld for review). The data use agreement bars deposit of any file in which a community forms a record, coded or not. The program code and the aggregate results behind every table and figure will be deposited in the SLEQ Dataverse. Scholars may apply to the consortium’s data steward for access.

#### References

Berinsky, Adam J. 2005. “The Perverse Consequences of Electoral Reform in the United States.” *American Politics Research* 33 (4): 471–91.

Bertrand, Marianne, Esther Duflo, and Sendhil Mullainathan. 2004. “How Much Should We Trust Differences-in-Differences Estimates?” *Quarterly Journal of Economics* 119 (1): 249–75.


… (the rest is in the original file)

## MS-26-0417\_R1\_response\_letter.docx

[Open the file](output/MS-26-0417_R1_response_letter.docx) · Word document, 43 KB

MS-26-0417, Research Note. Now titled “Earlier, Not Fewer: Village Early-Voting Sites and Turnout in Rural Alaska” (first submitted as “Fewer Voices, Earlier”).

\[Date of submission\]

Dear Professor Medina,

Thank you for the chance to revise, and please thank the reviewers. **The main finding of the first version was wrong, and this revision withdraws it.** Reviewer 2’s doubts about estimation and Reviewer 3’s question about how people vote led us to two faults that we should have caught ourselves.

**The outcome left out early ballots.** We measured turnout from each community’s precinct row in the Statement of Votes Cast. That row holds Election Day ballots only. Early, mailed, and question ballots are reported on district lines. When a site opened and people used it, their ballots left our count. The drop of 7.4 points was, in substance, that.

**Sites were not placed independently of turnout.** We wrote that the timing of openings was unrelated to turnout trends. In fact sites were offered first to communities whose last turnout had fallen furthest below their own average. Some rebound was to be expected with or without a site.

We now count every voter by any method, over voting-age population, and compare the 40 communities where a site opened with 31 that were offered one in the same rounds but where the offer fell through. The estimated effect is 0.9 points (standard error 1.1; 95 percent interval −1.3 to 3.0). Early voting rose by 9.8 points, and Election Day voting fell by 7.6. The sites changed when people voted, with little sign that they changed how many did. The title, abstract, argument, and conclusions are rewritten to match. We will understand if you want fresh reviewers to see it.

The note is about 2,600 words including references, with two tables, two figures, and a four-page supplement. Page numbers below refer to the revised manuscript. **The last page of this letter asks for an exemption from data deposit under section 9.2.** It names the data provider, which could identify us, so please hold it back from the reviewers.

#### Editor

**E1** *Reviewer 2’s points on estimation come first.*

They did come first, and they changed the result. We adopt the new estimator, clustering, the event study, and the second denominator. We depart from Reviewer 2 on three matters, each explained below: the comparison group (2.1), the two covariates (2.3), and what a passed pre-trend test settles (2.4).

**Where:** Design and Results, pp. 4–7; Table 2; Figure 2; supplement S3–S5.

**E2** *It has to stay a Research Note.*

It does. We declined a theory section (1.1) and moved further checks to the supplement.

**Where:** Throughout.

**E3** *Give readers outside Alaska a reason to care.*

We added a paragraph. Many jurisdictions report early and mailed ballots apart from precinct totals, and many programs go first to places that have just had a bad year. Either fact can mislead a study of convenience voting. Here each was worth about seven points, in opposite directions.

**Where:** Introduction, p. 2, first paragraph; Discussion, last paragraph, pp. 7–8.

**E4** *Reviewers 1 and 3 differ on how hard to press the conclusion; the editor leans towards Reviewer 1.*

We agree that a note should say one thing firmly, and it now does: the sites changed when people voted, not, as far as we can tell, how many. We could not press the conclusion Reviewer 1 wanted, because the evidence for it did not hold. On language we follow Reviewer 3.

**Where:** Title; abstract; p. 1; Discussion, pp. 7–8.

#### Reviewer 1

We are grateful for this generous reading, and sorry that the result it praised has not survived.

**1.1** *Expand the theory of Election Day as a social occasion to about two pages.*

We have not done this. The theory was there to explain a fall in turnout that did not happen. We keep one sentence on the social account and say in the Discussion that a social cost may exist and be offset by votes the sites make possible. We observe neither.

**Where:** Introduction, second paragraph, p. 1; Discussion, second paragraph, p. 7.

**1.2** *Say that states and partners should stop funding sites in communities like these.*

We cannot. No estimate that counts all ballots against the failed offers shows a loss. The note now says that turnout gives no reason to close the sites and no proof that they raise it.

**Where:** Discussion, last paragraph, pp. 7–8.

**1.3** *Report the effect by opening year, especially the most recent.*

We can do this in part. Four sites opened for 2022, and our data agreement bars any statistic for fewer than five communities. We therefore pool 2022 with 2018. The estimates are 0.95 (1.27) for the 22 sites opened for 2016 and 0.74 (1.98) for the 18 opened later. We do not give 2018 alone, because the 2022 figure could then be worked out. We would not read either as a forecast for a new site.

**Where:** Results, p. 5; Table S5, rows 10 and 11; supplement S5.

**1.4** *Move up the 13-point fall in rural turnout after 2016 and say more about disengagement.*

We have removed the claim. It came from the same fault in the outcome and from a change in registration. Ballots outside the precinct rows went from 12 percent of the total in 2008–2014 to 26 percent in 2018–2024. Registration went from 90 to 102 percent of voting-age population between 2016 and 2018, when automatic registration began. Counting all ballots over voting-age population, turnout averaged 54.0 percent through 2016 and 54.5 percent since. There is no fall to explain.

**Where:** Counting ballots, p. 3; Figure 1, p. 4.

**1.5** *Give the total number of votes the sites have cost.*

We have not, because we find no such cost. A total from the first version would have counted people who voted early as people who did not vote. A total from the new estimate would have an interval that runs from votes lost to votes gained.

**Where:** The abstract gives the estimate and its interval instead.

#### Reviewer 2

These comments did most to improve the paper.

**2.1** *Replace two-way fixed effects with Callaway and Sant’Anna (2021), never-treated comparison group, as the headline. Software defaults are fine.*

We use the group-time estimator for the headline, with the default base period (the last election before opening). We do not use every never-treated community as the headline comparison, though we report it beside our own. With all ballots counted it gives a *gain* of 6.77 points (0.87), and we think that figure is wrong. Communities were offered sites because the last election was low. That election is the default base, so the estimate includes the recovery from it. Figure 2B shows it: site communities stand well above the base before opening as well as after.

The 31 communities whose offers fell through were chosen by the same rule in the same round after the same kind of drop. They too are never treated, so this is your design with a narrower comparison group. It gives 0.87 (1.08). It also does not depend on the base: across three choices it runs from 0.9 to 1.2, while the estimate against all communities runs from −1.8 to 6.8.

The estimator alone would not have exposed the main fault. Applied as you suggest to our first outcome, it gives −1.58 (1.13), in which the missing ballots and the rebound nearly cancel.

**Where:** Design, pp. 4–5; Table 2; Figure 2; Table S3.

**2.2** *Cluster by community.*

Done throughout. On the first version’s baseline this raises the standard error from 0.69 to 0.88. Because the main comparison has 71 communities, we also report a permutation test within rounds (*p* = 0.43).

**Where:** Design, p. 5; Results, p. 5; Table S5 note.

**2.3** *Control for log registration and for the share of ballots cast before Election Day.*

We report both in the supplement but use neither in the main estimate. The second is an outcome of the treatment. A site raises that share by 14.2 points, so holding it fixed removes what a site does (Angrist and Pischke 2009). Log registration moved with automatic registration in 2017 and is itself measured after sites opened.

With log registration the fixed-effects estimate is 1.26 (0.92), and with both 0.96 (1.26), against 1.25 (0.92) with neither. To meet the concern behind the request, we adjust instead for population, registration rate, and distance measured before opening, each interacted with election: 1.16 (0.85).

**Where:** Results, p. 5; Table S5, rows 6 to 9.

**2.4** *Show an event study with every available lead and lag and a joint test of the leads. If it passes, that settles parallel trends.*

Figure 2 is the event study. It shows leads to the fifth election before opening and all lags. The sixth and seventh leads exist only for the four sites opened in 2022, so we must withhold them. In our comparison the joint test gives χ²(4) = 2.1, *p* = 0.71. Against all never-treated communities it rejects (*p* \< 0.001).

We do not think the pass settles the matter, and say so (Roth 2022). The test would miss, half the time, a steady drift that would move our estimate by 1.8 points. Nor could it have revealed the fault in our first outcome, which begins when a site opens. The case for the design rests on how offers were made.

**Where:** Results, pp. 6–7; Figure 2; Table S4 and supplement S4.

**2.5** *Show that the results hold with voting-age population; little difference expected.*

The denominator matters more than either of us expected. It removes the general decline (1.4), because registration outgrew the population after 2016. It matters less for the site effect once all ballots are counted: 0.87 (1.08) over voting-age population and 1.91 (1.22) over registration. With the average of earlier elections as the base, the registration version is 2.23 (0.96) and its interval excludes zero. We report that and explain why we prefer voting-age population, which is now the main denominator.

**Where:** Counting ballots, p. 3; Table 2; Results, p. 5; Table S5, rows 12 to 14.

**2.6** *Carry the exclusion of 2020 through to the new estimator.*

Done. The main estimate becomes 1.58 (1.20). The shift from Election Day to early voting is also there without 2020. The fall in mail voting shrinks to 0.75 (0.47) and can no longer be told from zero.

**Where:** Table 2, both panels; Results, p. 5; Table S5, rows 2 and 3.

#### Reviewer 3

Your question about how people vote is the one that showed us what our outcome was missing. Thank you.

**3.1** *List the communities with sites by name, with language group and opening year.*

We cannot. The data agreement, made on behalf of the member Tribes, forbids naming a community or describing it so that a knowledgeable reader could tell which it is. In communities this small, language group and opening year together could do that. We offer what we can: Table S2 compares the size, remoteness, and earlier turnout of communities where a site opened, where an offer fell through, and where none was made.

**Where:** Counting ballots, first paragraph, p. 3; Table S2.

**3.2** *Show Election Day, early, by-mail, and question ballots, with and without sites.*

Table 1 does this. With a site open, 22 percent of voters vote early, against 2 percent before. Table 2, Panel B, gives the effect on each method.

**Where:** Table 1, p. 4; Table 2, Panel B.

**3.3** *Say how communities came to have a site.*

We now describe the three rounds, the ranking on recent turnout, and why offers fell through. This replaces our statement that timing was unrelated to turnout trends, which was mistaken. The rule is now the basis of the design.

**Where:** Village voting and the early-voting sites, second paragraph, p. 2; Design, p. 4; supplement S2.

**3.4** *“Disengaged” is the wrong word; look again at the framing.*

You are right, and the evidence agrees with you. The word is gone, and so are “fewer voices,” the talk of decline, and the suggestion that these communities need repair. Turnout there has not fallen.

**Where:** Title, abstract, and throughout; see p. 3, last paragraph.

**3.5** *No source is given for the account of Election Day in the village; add quotations from poll workers or voters.*

We have cut the account. We had no source for it and have done no interviews to quote from. The Discussion says that we have no evidence on what happens at the polling place.

**Where:** Former section “Why a site might lower turnout,” removed; Discussion, second paragraph, p. 7.

**3.6** *Cite work on Native American voting and voting rights, such as McCool, Olson, and Robinson (2007) and Schroedel and Hart (2015).*

Both are cited, and they shape the framing: participation as a question of access and law, and of what the voting system offers.

**Where:** Village voting and the early-voting sites, first paragraph, p. 2.

With thanks for your care with this paper,

The authors, MS-26-0417

#### For the editorial office only: request for a data exemption (section 9.2)

*Please remove this page before the letter goes to reviewers.*

We ask for an exemption from depositing the community-level data.

**The restriction and who imposes it.** The data belong to the member Tribes of the Bering Rim Tribal Data Consortium and came to us under a data use agreement in force to 31 December 2028. It provides that no file in which a single community forms a record may be placed in any repository, open or restricted, with codes or without. It also bars naming communities, releasing the Consortium’s codes, and releasing any statistic for fewer than five communities or any count of voters below ten. This covers the turnout panel, the voting-method file, and the list of offers.

**What we will deposit.** The complete program that produces every number, table, and figure in the note, supplement, and this letter; its full results log; the values behind each table and figure; and a description of the input files and their variables. None of these holds a community record or code.

**How another scholar can apply.** By writing to the Data Steward, Bering Rim Tribal Data Consortium (currently Elijah Myers, emyers@beringrimdata.org). One command then reproduces the results.

## MS-26-0417\_R1\_supplement.docx

[Open the file](output/MS-26-0417_R1_supplement.docx) · Word document, 44 KB

This supplement describes the data and the offers (S1 and S2), shows how the comparison group and base election affect the estimate (S3), and reports the event studies (S4) and further checks (S5). Estimates are in percentage points with standard errors clustered by community. The data agreement bars naming communities and bars any statistic for fewer than five of them. Where a result is withheld for that reason we say so.

#### S1. Data and coverage

**Voter file.** A tribal data consortium built the file from the statewide voter lists it buys after each general election, each pulled 60 to 90 days after certification. People who later moved or died are therefore still counted where they voted. Voters are placed in the community where they were registered, wherever they cast the ballot, and in one method only. “Early in person” covers early and in-person absentee voting, at a village site or a hub office. “By mail” covers mail, fax, and online delivery.

**Certified returns.** Table S1 sets the file beside the certified Statement of Votes Cast. The precinct rows match Election Day credits. Early, absentee, and question ballots appear only on district lines. Credited voters come to 98.8 to 99.3 percent of certified ballots in every district and year. For Election Day voting the figure is the same with a site open (99.1 percent) as without (99.0 percent), so the gap in coverage cannot produce a site effect.

**Denominators.** Registration was 90.3 percent of estimated voting-age population in 2016 and 102.2 percent in 2018, the first general election after automatic registration through Permanent Fund Dividend applications. Registered voters outnumbered voting-age residents in 4 of 140 communities in 2016 and 102 in 2024. Population is the state demographer’s annual estimate, which is noisy in small places.

**Table S1. Certified ballots and voters credited in the voter file, four districts**

|                            | **2008** | **2010** | **2012** | **2014** | **2016** | **2018** | **2020** | **2022** | **2024** |
|----------------------------|----------|----------|----------|----------|----------|----------|----------|----------|----------|
| Precinct rows, certified   | 18,652   | 17,776   | 18,398   | 17,401   | 17,870   | 16,853   | 14,883   | 15,560   | 16,734   |
| Election Day, credited     | 18,453   | 17,596   | 18,227   | 17,257   | 17,696   | 16,680   | 14,736   | 15,413   | 16,558   |
| Early line, certified      | 484      | 438      | 501      | 456      | 1,041    | 1,536    | 2,744    | 1,851    | 2,109    |
| Early, credited            | 484      | 435      | 490      | 453      | 1,033    | 1,532    | 2,716    | 1,833    | 2,088    |
| Absentee line, certified   | 1,919    | 1,711    | 2,025    | 1,923    | 2,348    | 2,344    | 5,019    | 2,735    | 3,067    |
| By mail, credited          | 1,900    | 1,697    | 2,004    | 1,902    | 2,325    | 2,319    | 4,975    | 2,708    | 3,040    |
| Question line, certified   | 189      | 132      | 167      | 174      | 244      | 270      | 563      | 318      | 393      |
| Question, credited         | 186      | 132      | 166      | 172      | 244      | 266      | 556      | 311      | 388      |
| All, certified             | 21,244   | 20,057   | 21,091   | 19,954   | 21,503   | 21,003   | 23,209   | 20,464   | 22,303   |
| All, credited              | 21,023   | 19,860   | 20,887   | 19,784   | 21,298   | 20,797   | 22,983   | 20,265   | 22,074   |
| Credited as % of certified | 99.0     | 99.0     | 99.0     | 99.1     | 99.0     | 99.0     | 99.0     | 99.0     | 99.0     |
| % not in a precinct row    | 12.2     | 11.4     | 12.8     | 12.8     | 16.9     | 19.8     | 35.9     | 24.0     | 25.0     |

*Note:* District lines include the six permanent by-mail precincts, which are not in the panel. All years on 2024 district boundaries.

#### S2. The offers

**Rule.** In 2015, 2017, and 2021 communities were ranked on turnout in the latest general election minus their own mean over the three before it. Turnout for this purpose was all credited voters over voting-age population. Offers went down the list from the largest drop until the round’s money was committed: 40, 24, and seven. A community already offered a site was not ranked again. We can rebuild all 71 offers, in order, from the voter file.

**What happened next.** Forty sites opened: 22 for 2016, 14 for 2018, and four for 2022. The other offers fell through (18, 10, and three) and were not carried over. The recorded reasons were that no official was found, trained, or kept (16), that there was no room, heat, or phone line (9), that the local council asked to wait (4), and that a trainer could not fly in (2). Table S2 shows that the groups are alike in size, remoteness, earlier turnout, and the drop that brought the offer.

**Table S2. Communities by offer status**

|                                                      | **Site opened** | **Offer fell through** | **Never offered** |
|------------------------------------------------------|-----------------|------------------------|-------------------|
| Communities                                          | 40              | 31                     | 69                |
| Voting-age population, mean                          | 273             | 261                    | 274               |
| Registered voters, mean                              | 263             | 253                    | 265               |
| Miles to nearest hub, mean                           | 72              | 76                     | 69                |
| Turnout 2008–2014, all ballots / voting-age pop. (%) | 54.9            | 53.7                   | 53.0              |
| Turnout 2018–2024, all ballots / voting-age pop. (%) | 56.0            | 53.8                   | 54.0              |
| Drop used for ranking, mean (points)                 | −7.8            | −8.2                   | –                 |

*Note:* Means over all nine elections unless stated.

#### S3. Why the comparison group matters

Communities were chosen on a low last election relative to the three before it. That election is therefore too low as a base, and the three before it are too high. Table S3 shows the consequence. Against communities that never had a site, the estimate runs from −1.8 to 6.8 points depending only on the base. Against offers that fell through, where both sides were picked by the same rule, it stays between 0.9 and 1.2. The default settings of the usual software (never-treated comparison group, last period as base) give the least reliable figure here.

**Table S3. Group-time estimates by measure, comparison group, and base**

| **Base**                          | **All ballots / voting-age pop. v. never had a site** | **All ballots / voting-age pop. v. offer fell through** | **Precinct row / registered v. never had a site** | **Precinct row / registered v. offer fell through** |
|-----------------------------------|-------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------|-----------------------------------------------------|
| Last election before opening      | 6.77 (0.87)                                           | 0.87 (1.08)                                             | −1.58 (1.13)                                      | −6.90 (1.44)                                        |
| Mean of all earlier elections     | 0.61 (0.71)                                           | 1.15 (0.84)                                             | −7.58 (0.87)                                      | −6.80 (1.08)                                        |
| Mean of the three before the last | −1.75 (0.72)                                          | 1.01 (0.85)                                             | −9.85 (0.88)                                      | −6.89 (1.09)                                        |

*Note:* Average over 174 community-elections with a site open.

One combination deserves a warning. The precinct measure, the never-treated comparison group, and the last-election base together give −1.6 (1.13), close to zero. That is an accident. The missing early ballots pull it down by about as much as the rebound pushes it up.

#### S4. Event studies

Table S4 gives the estimates in Figure 2. The sixth and seventh elections before opening can be seen only for the four sites opened in 2022 and are withheld.

**Table S4. Turnout before and after opening, all ballots over voting-age population**

| **Elections since opening** | **Offer fell through: estimate (SE)** | **Communities, opened / fell through** | **Never had a site: estimate (SE)** | **Communities, opened / never** |
|-----------------------------|---------------------------------------|----------------------------------------|-------------------------------------|---------------------------------|
| −5                          | −2.19 (1.82)                          | 18 / 13                                | 3.87 (1.20)                         | 18 / 100                        |
| −4                          | 0.55 (1.04)                           | 40 / 31                                | 8.42 (0.87)                         | 40 / 100                        |
| −3                          | −0.08 (1.27)                          | 40 / 31                                | 9.20 (0.97)                         | 40 / 100                        |
| −2                          | −1.18 (1.41)                          | 40 / 31                                | 8.21 (0.81)                         | 40 / 100                        |
| −1 (base)                   | 0                                     |                                        | 0                                   |                                 |
| 0                           | −0.67 (1.65)                          | 40 / 31                                | 5.09 (1.32)                         | 40 / 100                        |
| 1                           | 2.21 (1.73)                           | 40 / 31                                | 7.14 (1.19)                         | 40 / 100                        |
| 2                           | 0.55 (1.42)                           | 36 / 28                                | 7.24 (1.31)                         | 36 / 100                        |
| 3                           | 1.92 (1.73)                           | 36 / 28                                | 7.15 (1.22)                         | 36 / 100                        |
| 4                           | 0.07 (1.82)                           | 22 / 18                                | 7.77 (1.49)                         | 22 / 100                        |
| Joint test of leads         | χ²(4) = 2.1, p = 0.71                 |                                        | χ²(4) = 234.9, p \< 0.001           |                                 |

*Note:* For a 95 percent band that covers all estimates at once, multiply standard errors by 2.67 (both columns) in place of 1.96.

**What the test could miss.** Following Roth (2022), suppose turnout in the two groups had been drifting apart by a steady amount each election. The joint test would detect a drift of 0.6 points per election half the time, and one of 0.9 points 80 percent of the time. A drift at the first rate would move the main estimate by 1.8 points in the direction of the drift, and at the second by 2.4. So the test alone cannot rule out bias as large as the estimate. But a drift large enough to hide a loss of seven points would almost certainly have been detected (power above 0.99).

#### S5. Further checks

Table S5 varies the main estimate. Some rows need comment.

**Local decisions.** Seven offers were put off by a council or declined by the local hosts, which may reflect local views about voting. Without them the estimate is 0.7.

**Covariates.** Rows 7 to 9 use a regression with community and round-by-election fixed effects (row 6). Row 7 adds mean log voting-age population, mean registration rate, and distance to the hub, all taken before opening, each interacted with election. Row 9 adds the share of ballots cast before Election Day, which a site raises by 14.2 points (0.96). It holds fixed the very thing a site changes, so it does not estimate the effect of a site (Angrist and Pischke 2009). We show it because a reviewer asked.

**Opening year.** We pool the four sites opened in 2022 with those opened in 2018. A separate figure for 2018 is withheld as well, since the 2022 figure could be worked out from it.

**Table S5. Variations on the main estimate**

|                                                          | **Estimate** | **Std. error** | **95% interval** |
|----------------------------------------------------------|--------------|----------------|------------------|
| 1\. Main estimate                                        | 0.87         | 1.08           | −1.25 to 3.00    |
| 2\. Without 2020                                         | 1.58         | 1.20           | −0.79 to 3.94    |
| 3\. Base: mean of all earlier elections, without 2020    | 1.43         | 0.90           | −0.34 to 3.20    |
| 4\. Weighted by voting-age population                    | 1.24         | 0.92           | −0.56 to 3.05    |
| 5\. Without seven offers put off or declined locally     | 0.66         | 1.21           | −1.72 to 3.04    |
| 6\. Community and round-by-election fixed effects        | 1.25         | 0.92           | −0.57 to 3.06    |
| 7\. Row 6 plus pre-opening covariates by election        | 1.16         | 0.85           | −0.50 to 2.82    |
| 8\. Row 6 plus log registration                          | 1.26         | 0.92           | −0.55 to 3.06    |
| 9\. Row 8 plus share of ballots cast before Election Day | 0.96         | 1.26           | −1.52 to 3.44    |
| 10\. Sites opened for 2016 (22, against 18)              | 0.95         | 1.27           | −1.54 to 3.44    |
| 11\. Sites opened for 2018 or 2022 (18, against 13)      | 0.74         | 1.98           | −3.13 to 4.62    |
| 12\. Outcome: registered / voting-age population         | −1.95        | 0.79           | −3.50 to −0.40   |
| 13\. Outcome: all ballots / registered                   | 1.91         | 1.22           | −0.48 to 4.31    |
| 14\. Row 13, base: mean of all earlier elections         | 2.23         | 0.96           | 0.35 to 4.10     |

*Note:* Rows 1 to 11: all ballots over voting-age population, compared with offers that fell through in the same round. Permutation *p* for row 1, shuffling opened and failed offers within rounds 9,999 times: 0.43.

Rows 12 to 14 concern the denominator. Over registered voters the estimate is larger, and in row 14 its interval excludes zero. Row 12 shows why. Registration rose less where sites opened, which shrinks the denominator and lifts the ratio without any more people voting. We know of no reason a site should slow registration. We prefer the denominator that registration rules do not move, but a reader who prefers registration should read the evidence as pointing to a gain of about two points, and again not to a loss.

#### References

Angrist, Joshua D., and Jörn-Steffen Pischke. 2009. *Mostly Harmless Econometrics: An Empiricist’s Companion*. Princeton, NJ: Princeton University Press.

Roth, Jonathan. 2022. “Pretest with Caution: Event-Study Estimates after Testing for Parallel Trends.” *American Economic Review: Insights* 4 (3): 305–22.
