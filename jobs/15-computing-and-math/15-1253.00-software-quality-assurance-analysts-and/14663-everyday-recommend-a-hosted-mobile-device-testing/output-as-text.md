# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TO7\_Device\_Testing\_Evaluation\_Figures.xlsx

[Open the file](output/TO7_Device_Testing_Evaluation_Figures.xlsx) · Excel workbook, 348 KB

**Sheet: Summary**

| Task Order 7: device testing service, summary of figures |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is linked to the sheet named in column E. Prices are before tax. |   |   |   |   |
| Recommended order: DevicePier Team plan, quote DP-26-04417 | Quantity | Unit price | First year | Sheet |
| Parallel session, 12 months | 5 | 2760 | 13800 | Cost |
| Platform fee, 12 months | 1 | 1200 | 1200 | Cost |
| Onboarding, two remote sessions | 1 | 0 | 0 | Cost |
| Total before tax, July 1, 2026 to June 30, 2027 |   |   | 15000 | Cost |
| Result at the size each service needs | DevicePier | Handrail | Tapfield | Sheet |
| What would be bought | Team plan, 5 sessions | Team plan, 7 sessions, Extended group, 1 added user | Scale bundle, 6 sessions in use, extra minutes | Cost |
| Rider sessions covered | 0.8997 | 0.8082 | 0.8062 | Coverage |
| Sessions needed for the nightly run | 5 | 7 | 6 | Run time |
| Share of the nightly window left over | 0.2345 | 0.1964 | 0.1901 | Run time |
| First attempts that failed because of the service | 0.006 | 0.0238 | 0.0143 | Reliability |
| First-year price as quoted at five sessions | 15000 | 8700 | 7800 | Cost |
| First-year cost at the size needed | 15000 | 13020 | 23806.4 | Cost |
| Meets all six mandatory requirements? | Yes | Yes | No | Requirements |
| Points out of 100 | 92.1923 | 75.2061 | Not scored | Points |
| Tapfield misses M6: it charges by the minute, and the nightly run needs far more minutes than its largest bundle holds. Attachment B gives no points to a service that misses a mandatory requirement. |   |   |   |   |
| Colors: blue figures are typed-in inputs or judgments, black figures are formulas or source data, shaded rows are the results carried into the report. |   |   |   |   |

**Sheet: Requirements**

| Mandatory requirements M1 to M6 |   |   |   |   |
|---|---|---|---|---|
| Each service tested on the plan and quantities it would need, from Attachment B section 2. |   |   |   |   |
| No. | Requirement | DevicePier<br>5 sessions | Handrail<br>7 sessions, Extended group, 1 added user | Tapfield<br>Scale bundle and extra minutes |
| M1 | Real phones, iOS and Android | Meets. Real devices only; both platforms on the list | Meets. Real devices only; both platforms on the list | Meets. Real devices only; both platforms on the list |
| M2 | Covers at least 75% of rider sessions | Meets. 90.0% covered | Meets. 80.8% covered with the Extended group | Meets. 80.6% covered |
| M3 | Nightly run fits with 15% of the window left | Meets. 5 sessions leave 23.5% | Meets. 7 sessions leave 19.6% | Meets. 6 sessions leave 19.0% |
| M4 | QR scanning from a supplied image, iOS and Android | Meets. Works on both | Meets. Works on both after a change to our camera helper code | Meets. Works on both |
| M5 | U.S. storage, and a SOC 2 Type II report issued on or after May 1, 2025 | Meets. Ohio and Virginia. Report issued February 20, 2026 | Meets. Reno, Nevada. Report issued September 12, 2025 | Meets. us-central region. Report issued November 18, 2025 |
| M6 | First-year cost \$16,000 or less | Meets. \$15,000 for the year | Meets. \$13,020 for the year | DOES NOT MEET. \$23,806, over by \$7,806 |
| All six | Meets every mandatory requirement? | Yes | Yes | No |
| M1, M4 and M5 come from the quotes and the trial feature checks and are typed in. M2, M3 and M6 are calculated. The SOC 2 dates are the providers' statements in their quotes; the reports themselves have not been seen. |   |   |   |   |

**Sheet: Coverage**

| Rider phone coverage (M2 and 25 points) |   |   |   |   |   |
|---|---|---|---|---|---|
| Share of KVT Ride sessions, February 1 to April 30, 2026, whose phone model and major OS version are on offer in a U.S. data center. |   |   |   |   |   |
| Measure | DevicePier | Handrail, Core group only | Handrail, Core and Extended | Tapfield |   |
| Sessions in the period, (other) included | 86891 | 86891 | 86891 | 86891 |   |
| Sessions covered | 78175 | 53387 | 70229 | 70049 |   |
| Share covered | 0.8997 | 0.6144 | 0.8082 | 0.8062 |   |
| Margin over the 75% required | 0.1497 | -0.1356 | 0.0582 | 0.0562 |   |
| Meets M2? | Yes | No | Yes | Yes |   |
| Handrail meets M2 only with the Extended device group, so that option is in its cost. Analytics reports 1,560 sessions as (other); they stay in the total and cannot be covered by anyone. Phones in Frankfurt (DevicePier) and eu-west (Tapfield) are not counted. We took Tapfield's us-central region to … |   |   |   |   |   |
| By platform |   |   |   |   |   |
| Platform | DevicePier | Handrail, Core group only | Handrail, Core and Extended | Tapfield | Sessions |
| Android | 0.8798 | 0.4471 | 0.7469 | 0.7952 | 45707 |
| iOS | 0.958 | 0.8316 | 0.9108 | 0.8506 | 39624 |
| The six phones in the nightly run: units on offer in U.S. data centers |   |   |   |   |   |
| Phone | Major OS | DevicePier | Handrail (group) | Tapfield |   |
| Galaxy A15 5G | 15 | 17 | 10 (Core) | 10 |   |
| Galaxy A16 5G | 16 | 13 | 9 (Extended) | 16 |   |
| Moto G Power 5G (2024) | 14 | 15 | 10 (Core) | 18 |   |
| iPhone 13 | 26 | 13 | 9 (Core) | 11 |   |
| iPhone 15 | 26 | 11 | 12 (Core) | 12 |   |
| iPhone 11 | 18 | 16 | 13 (Core) | 17 |   |
| Without the Extended group, Handrail cannot run the Galaxy A16 5G on Android 16, which the nightly plan requires. |   |   |   |   |   |
| Largest groups of riders DevicePier does not cover |   |   |   |   |   |
| Phone | Major OS | Rider sessions | Share of all sessions | Handrail, both groups | Tapfield |
| Moto G 5G (2024) | 15 | 754 | 0.0087 | Not covered | Covered |
| REVVL 7 5G | 14 | 657 | 0.0076 | Not covered | Covered |
| OnePlus Nord N30 5G | 14 | 628 | 0.0072 | Not covered | Not covered |
| Moto G Play (2024) | 13 | 609 | 0.007 | Not covered | Covered |
| TCL 50 XL 5G | 14 | 550 | 0.0063 | Not covered | Not covered |
| iPhone SE (2nd generation) | 26 | 548 | 0.0063 | Covered | Covered |
| Moto G Stylus 5G (2023) | 14 | 458 | 0.0053 | Not covered | Not covered |
| Galaxy A25 5G | 14 | 327 | 0.0038 | Not covered | Not covered |

**Sheet: Run time**

| Nightly run time and sessions needed (M3) |   |   |   |   |
|---|---|---|---|---|
| Session times measured in the April 2026 trial, applied to the nightly plan that starts July 1, 2026. |   |   |   |   |
| Step | DevicePier | Handrail | Tapfield | How it is worked out |
| Wait for a phone, average seconds | 1.9789 | 4.9753 | 8.2713 | Trial, first attempts that passed |
| Phone reserved to app open, average seconds | 19.9118 | 44.0793 | 32.92 | Same |
| The test itself, average seconds | 80.4286 | 101.316 | 88.7175 | Same |
| Time one test ties up a session, average seconds | 102.319 | 150.371 | 129.909 | Sum of the three |
| Tests in one night | 606 | 606 | 606 | 102 Android cases on 3 phones, plus 100 iOS cases on 3 phones |
| Phone time for one night, minutes | 1033.42 | 1518.74 | 1312.08 | Average time x tests |
| Usable minutes per session | 229.5 | 229.5 | 229.5 | 270-minute window less 15% |
| Sessions needed, exact | 4.5029 | 6.6176 | 5.7171 | Phone time / usable minutes |
| Sessions needed | 5 | 7 | 6 | Rounded up |
| Length of the run at that size, minutes | 206.685 | 216.963 | 218.68 | Phone time / sessions, before retries |
| Expected finish, Central time, before retries | 03:26 | 03:36 | 03:38 | Started at 12:00 a.m. Must finish by 4:30 a.m. |
| Share of the window left over | 0.2345 | 0.1964 | 0.1901 | 15% or more required by M3 |
| Meets M3 at that size? | Yes | Yes | Yes |   |
| Other sizes |   |   |   |   |
| Share of the window left over | DevicePier | Handrail | Tapfield | Reading |
| With one session fewer | 0.0431 | 0.0625 | 0.0281 | Below 15% for all three, so one fewer is not enough |
| With five sessions, as the quotes were requested | 0.2345 | -0.125 | 0.0281 | Negative = the run would pass 4:30 a.m. |
| Tests a night that the size needed can carry | 672 | 641 | 635 | The plan has 606 |
| Checks on the method |   |   |   |   |
| Check | DevicePier | Handrail | Tapfield | Reading |
| Average seconds, all first attempts, failed ones included | 101.609 | 147.225 | 130.527 | Alternative average |
| Sessions needed on that average | 5 | 7 | 6 | Same answer |
| Sessions if bench times were used instead | 4 | 4 | 4 | Too low. Bench times leave out waiting for and starting a phone, so M3 does not allow them |
| Are the 42 trial cases typical of the nightly run? | Trial cases | All nightly cases |   |   |
| Average bench time, Android, seconds | 72.381 | 72.1569 |   |   |
| Average bench time, iOS, seconds | 77.3571 | 76.66 |   |   |
| The two sets average within one second of each other, so the trial average can be applied to all 606 tests. The trial ran two sessions at a time on four of the six nightly phones; larger numbers of sessions, the Galaxy A16 5G and the iPhone 15 were not tried. |   |   |   |   |

**Sheet: Reliability**

| Reliability in the trial (20 points) |   |   |   |   |
|---|---|---|---|---|
| First attempts only. 42 cases on 4 phones for 5 nights = 840 first attempts per service. |   |   |   |   |
| First attempts that failed | Cause | DevicePier | Handrail | Tapfield |
| First attempts in the trial |   | 840 | 840 | 840 |
| SessionNotCreatedException: no device available within 300 s | Service | 0 | 5 | 7 |
| Device went offline during session | Service | 3 | 7 | 4 |
| Tunnel connection reset by remote host | Service | 0 | 6 | 0 |
| SessionNotCreatedException: device failed health check, session released | Service | 2 | 0 | 0 |
| WebDriverAgent could not be started on device | Service | 0 | 2 | 0 |
| App install failed: INSTALL\_FAILED\_INSUFFICIENT\_STORAGE | Service | 0 | 0 | 1 |
| AssertionError: receipt total expected '\$2.50' got '\$2.5' (KVR-1187) | App | 20 | 20 | 20 |
| TimeoutException: alert banner not visible after 20 s | Test script | 8 | 7 | 4 |
| StaleElementReferenceException: trip\_result\_row | Test script | 2 | 4 | 4 |
| HTTP 503 from staging-api.halstedfare.com | Staging server | 0 | 20 | 0 |
| All failed first attempts |   | 35 | 71 | 40 |
| Of these, caused by the service |   | 5 | 20 | 12 |
| Share of first attempts that failed because of the service |   | 0.006 | 0.0238 | 0.0143 |
| Reliability points on the Attachment B scale (Tapfield not scored, see Points) |   | 20 | 10 | Not scored |
| For information: share of all failures, whatever the cause |   | 0.0417 | 0.0845 | 0.0476 |
| For information: service share if staging-server failures also leave the total |   | 0.006 | 0.0244 | 0.0143 |
| How each failure was put to a cause |   |   |   |   |
| Service: no phone free within 300 seconds, phone dropped offline, phone failed its health check, control software on the iPhone did not start, phone out of storage, or tunnel reset. The trial notes record that our runner and firewall logged no drop for any of the tunnel resets. |   |   |   |   |
| App: the Spanish receipt drops the last zero on totals (KVR-1187). It failed all 20 times on every service and fails on the office bench. |   |   |   |   |
| Test script: the bus-arriving alert case waits a fixed 20 seconds, and the trip-planner case has a stale-element error. Both also fail on the bench. |   |   |   |   |
| Staging server: our server was down from about 1:10 to 1:32 a.m. on April 22. Handrail was on trial that night. All 20 first attempts that failed with error 503 fall inside that time and are not held against it. |   |   |   |   |

**Sheet: Cost**

| First-year cost (M6 and 25 points) |   |   |   |   |
|---|---|---|---|---|
| Each service at the size it needs, next to the five-session quote as received. All prices before tax. |   |   |   |   |
| DevicePier: Team plan |   |   |   |   |
| Item | Quantity | Unit price | First year | Basis |
| Parallel session, 12 months | 5 | 2760 | 13800 | Rate for the quantity ordered applies to every session |
| Platform fee, 12 months | 1 | 1200 | 1200 | One per organization |
| Onboarding, two remote sessions | 1 | 0 | 0 | Waived on orders by June 30, 2026. Otherwise \$750 |
| Total, DevicePier |   |   | 15000 | Ten users and single sign-on are included |
| Handrail: Team plan |   |   |   |   |
| Item | Quantity | Unit price | First year | Basis |
| Concurrent session, annual | 7 | 1620 | 11340 | Rate for the total number applies to every session |
| Extended device group | 1 | 1500 | 1500 | Needed for M2 and for the Galaxy A16 5G in the nightly run |
| Additional named user | 1 | 180 | 180 | Six users needed, five included |
| Total, Handrail |   |   | 13020 | Single sign-on (\$900) is optional and not included |
| Tapfield: device minutes in the year |   |   |   |   |
| Step | Minutes |   |   | Basis |
| Minutes charged per first attempt, average | 2.5013 |   |   | Trial, first attempts that passed. Phone reserved to released, each session rounded up to a full minute |
| Minutes charged per test, retries included | 2.575 |   |   | All minutes in the trial / 840 tests. Sessions that never got a phone are free |
| Nightly run, year | 405717 |   |   | Per test x 606 tests x 260 nights |
| Live testing, year | 14400 |   |   | 20 hours a month |
| Device minutes in the year | 420117 |   |   |   |
| Tapfield: bundles compared | Minutes included | Extra minutes | First year | Basis |
| Growth bundle plus extra minutes | 120000 | 300117 | 24306.4 | \$7,800 plus \$0.055 a minute |
| Scale bundle plus extra minutes | 240000 | 180117 | 23806.4 | \$13,900 plus \$0.055 a minute |
| Total, Tapfield (the cheaper bundle) |   |   | 23806.4 | Ten sessions at once and all users are included |
| For information: Scale bundle with no retries at all |   | 168497 | 23167.3 | Lowest case. Still over the limit |
| Comparison |   |   |   |   |
|   | DevicePier | Handrail | Tapfield | Note |
| Quote as received, five sessions | 15000 | 8700 | 7800 | Tapfield quoted the Growth bundle |
| First-year cost at the size needed | 15000 | 13020 | 23806.4 |   |
| Under (over) the \$16,000 limit | 1000 | 2980 | -7806.44 |   |
| Meets M6? | Yes | Yes | No |   |
| DevicePier: other cases to know about |   |   |   |   |
| Case | Sessions |   | First year | Reading |
| Order placed after June 30, onboarding not waived | 5 |   | 15750 | Within the limit |
| Four sessions | 4 |   | 12960 | Cheaper, but leaves about 4% of the window. Fails M3 |
| Six sessions | 6 |   | 17760 | Over the \$16,000 limit. Fails M6 |

**Sheet: Points**

| Points (Attachment B section 3) |   |   |   |   |
|---|---|---|---|---|
| Only services that meet all six mandatory requirements receive points. |   |   |   |   |
| Result | DevicePier | Handrail | Tapfield | Maximum |
| Meets every mandatory requirement? | Yes | Yes | No |   |
| Rider phone coverage | 22.4923 | 20.2061 | Not scored | 25 |
| Reliability in trial | 20 | 10 | Not scored | 20 |
| Fit with the app and suite | 18 | 14 | Not scored | 20 |
| First-year cost | 21.7 | 25 | Not scored | 25 |
| Support and administration | 10 | 6 | Not scored | 10 |
| Total | 92.1923 | 75.2061 | Not scored | 100 |
| Used for the cost points | DevicePier | Handrail | Tapfield |   |
| First-year cost, services that meet every requirement | 15000 | 13020 |   |   |
| Findings behind the fit and support points |   |   |   |   |
| Item | DevicePier | Handrail | Tapfield |   |
| Fit (a): runs the existing suite | Connection settings only | Connection settings, plus about 60 lines in our shared camera and fingerprint helpers | Connection settings only |   |
| Fit (b): fingerprint or face sign-in, and phone location | All work on both platforms | No fingerprint on Android; our helper falls back to a password, so the fingerprint step is not tested. Rest works | All work on both platforms |   |
| Fit (c): no connection and slow connection | Both work on both platforms, switchable during a test | Slow works. No connection needs a workaround on both platforms | Slow works. No connection needs a workaround on both platforms |   |
| Fit (d): TalkBack and VoiceOver in live sessions | TalkBack works. VoiceOver cannot be turned on | Both work | TalkBack works. VoiceOver cannot be turned on |   |
| Support: covers the nightly window, outage answered within 4 hours | Staffed 24 hours, Monday to Friday Eastern. Outage reply within 2 hours | Monday to Friday, 8 a.m. to 6 p.m. Pacific. Reply next business day | Staffed 24 hours, 7 days. Outage reply within 1 hour |   |
| Single sign-on | Included | Extra, \$900 a year | Included |   |
| Points given on those findings | DevicePier | Handrail | Tapfield | Maximum |
| Fit (a) | 5 | 3 | Not scored | 5 |
| Fit (b) | 5 | 3 | Not scored | 5 |
| Fit (c) | 5 | 3 | Not scored | 5 |
| Fit (d) | 3 | 5 | Not scored | 5 |
| Support | 5 | 3 | Not scored | 5 |
| Single sign-on | 5 | 3 | Not scored | 5 |
| Support: weekday nightly runs start 12:00 a.m. Central, which is 1:00 a.m. Eastern the same day, so DevicePier's Monday to Friday cover includes every run from Monday to Friday morning, the pattern used in the trial. |   |   |   |   |
| Does the result depend on close calls? |   |   |   |   |
| Change | DevicePier | Handrail | DevicePier lead |   |
| As scored | 92.1923 | 75.2061 | 16.9862 |   |
| Handrail buys single sign-on, \$900 more | 93.6923 | 75.2061 | 18.4862 |   |
| DevicePier pays list price for onboarding | 91.1589 | 75.2061 | 15.9529 |   |
| Handrail given full reliability points | 92.1923 | 85.2061 | 6.9862 |   |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Blue figures are typed in from the source named. Change one and every sheet recalculates. |   |   |
| Requirements | Value | Source |
| Coverage required (M2) | 0.75 | Attachment B, M2 |
| Share of the window left over (M3) | 0.15 | Attachment B, M3 |
| First-year cost limit (M6) | 16000 | Attachment B, M6 |
| Use | Value | Source |
| Nightly window, minutes (12:00 to 4:30 a.m. Central) | 270 | Suite inventory, Nightly run sheet |
| Nights in the year | 260 | Suite inventory, Nightly run sheet |
| Android phones in the nightly run | 3 | Suite inventory, Nightly run sheet |
| iPhones in the nightly run | 3 | Suite inventory, Nightly run sheet |
| Live hands-on testing, hours a month | 20 | Attachment B, section 1 |
| Named users | 6 | Attachment B, section 1 |
| Sessions asked for in the quotes | 5 | The three quotes |
| DevicePier, quote DP-26-04417 | Value | Source |
| Team plan session, 1 to 4 sessions | 2940 | Quote page 1 |
| Team plan session, 5 to 9 sessions | 2760 | Quote page 1 |
| Team plan session, 10 or more sessions | 2520 | Quote page 1 |
| Platform fee | 1200 | Quote page 1 |
| Onboarding, if ordered by June 30, 2026 | 0 | Quote page 1. List price \$750, waived by June 30 |
| Onboarding, list price if ordered later | 750 | Quote page 1 |
| Handrail, quote Q-20931 | Value | Source |
| Team plan session, 1 to 5 sessions | 1740 | Quote page 1 |
| Team plan session, 6 to 10 sessions | 1620 | Quote page 1 |
| Team plan session, 11 to 20 sessions | 1500 | Quote page 1 |
| Extended device group | 1500 | Quote page 1, option |
| Additional named user | 180 | Quote page 1, option |
| Named users included | 5 | Quote page 1 |
| Single sign-on (optional, not in the cost) | 900 | Quote page 1, option |
| Tapfield, quote TF-7786 | Value | Source |
| Growth bundle | 7800 | Quote page 1 |
| Growth bundle, device minutes | 120000 | Quote page 1 |
| Scale bundle | 13900 | Quote page 1 |
| Scale bundle, device minutes | 240000 | Quote page 1 |
| Extra minute | 0.055 | Quote page 1 |

**Sheet: Data riders**

| Rider device report with coverage tests |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: rider\_devices\_2026-02-01\_2026-04-30.csv, all 315 rows. Columns G to K are formulas: 1 = covered, 0 = not covered. Carrier versions share one device name, so they match as one model. |   |   |   |   |   |   |   |   |   |   |
| Platform | Brand | Model code | Device name | OS with version | Sessions | Major OS | DevicePier | Handrail, Core only | Handrail, Core and Extended | Tapfield |
| Android | Samsung | SM-A166U | Galaxy A16 5G | Android 16 | 1953 | 16 | 1 | 0 | 1 | 1 |
| Android | Samsung | SM-A156U | Galaxy A15 5G | Android 15 | 1944 | 15 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A146U | Galaxy A14 5G | Android 15 | 1811 | 15 | 1 | 0 | 1 | 1 |
| (other) | (other) | (other) | (other) | (other) | 1560 | none | 0 | 0 | 0 | 0 |
| iOS | Apple | iPhone14,5 | iPhone 13 | iOS 26.4 | 1522 | 26 | 1 | 1 | 1 | 1 |
| Android | Motorola | moto g power 5G - 2024 | Moto G Power 5G (2024) | Android 14 | 1417 | 14 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone15,4 | iPhone 15 | iOS 26.4 | 1401 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A156U | Galaxy A15 5G | Android 16 | 1255 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A166U | Galaxy A16 5G | Android 15 | 1227 | 15 | 1 | 0 | 1 | 1 |
| Android | Motorola | moto g power 5G - 2024 | Moto G Power 5G (2024) | Android 15 | 1142 | 15 | 1 | 0 | 1 | 1 |
| iOS | Apple | iPhone14,5 | iPhone 13 | iOS 26.3.1 | 1104 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S921U | Galaxy S24 | Android 16 | 1095 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S911U | Galaxy S23 | Android 16 | 1060 | 16 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone14,7 | iPhone 14 | iOS 26.4 | 1051 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A136U | Galaxy A13 5G | Android 14 | 1033 | 14 | 1 | 0 | 1 | 1 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 26.4 | 972 | 26 | 1 | 1 | 1 | 1 |
| Android | Motorola | moto g 5G - 2024 | Moto G 5G (2024) | Android 14 | 969 | 14 | 1 | 0 | 1 | 1 |
| iOS | Apple | iPhone17,3 | iPhone 16 | iOS 26.4 | 944 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A037U | Galaxy A03s | Android 13 | 943 | 13 | 1 | 0 | 1 | 1 |
| Android | Samsung | SM-A366U | Galaxy A36 5G | Android 16 | 940 | 16 | 1 | 0 | 1 | 1 |
| iOS | Apple | iPhone15,4 | iPhone 15 | iOS 26.3.1 | 928 | 26 | 1 | 1 | 1 | 1 |
| Android | Google | Pixel 7a | Pixel 7a | Android 16 | 916 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S931U | Galaxy S25 | Android 16 | 910 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S156V | Galaxy A15 5G | Android 15 | 875 | 15 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S901U | Galaxy S22 | Android 16 | 863 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A146U | Galaxy A14 5G | Android 14 | 857 | 14 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A256U | Galaxy A25 5G | Android 15 | 853 | 15 | 1 | 0 | 0 | 1 |
| Android | Samsung | SM-G991U | Galaxy S21 | Android 15 | 840 | 15 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone14,7 | iPhone 14 | iOS 26.3.1 | 794 | 26 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 26.3.1 | 791 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S166V | Galaxy A16 5G | Android 16 | 760 | 16 | 1 | 0 | 1 | 1 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 18.7.2 | 758 | 18 | 1 | 1 | 1 | 1 |
| Android | Motorola | moto g 5G - 2024 | Moto G 5G (2024) | Android 15 | 754 | 15 | 0 | 0 | 0 | 1 |
| iOS | Apple | iPhone13,2 | iPhone 12 | iOS 26.4 | 752 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A546U | Galaxy A54 5G | Android 15 | 730 | 15 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A256U | Galaxy A25 5G | Android 16 | 728 | 16 | 1 | 0 | 0 | 0 |
| iOS | Apple | iPhone17,3 | iPhone 16 | iOS 26.3.1 | 720 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S146VL | Galaxy A14 5G | Android 15 | 705 | 15 | 1 | 0 | 1 | 1 |
| Android | Samsung | SM-S928U | Galaxy S24 Ultra | Android 16 | 698 | 16 | 1 | 1 | 1 | 1 |
| Android | T-Mobile | TMRV07G | REVVL 7 5G | Android 14 | 657 | 14 | 0 | 0 | 0 | 1 |
| Android | Samsung | SM-A546U | Galaxy A54 5G | Android 16 | 653 | 16 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 18.6.2 | 609 | 18 | 1 | 1 | 1 | 1 |
| Android | Motorola | moto g play - 2024 | Moto G Play (2024) | Android 13 | 609 | 13 | 0 | 0 | 0 | 1 |
| iOS | Apple | iPhone13,2 | iPhone 12 | iOS 26.3.1 | 597 | 26 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone11,8 | iPhone XR | iOS 18.7.2 | 593 | 18 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone17,2 | iPhone 16 Pro Max | iOS 26.4 | 565 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S156V | Galaxy A15 5G | Android 16 | 564 | 16 | 1 | 1 | 1 | 1 |
| Android | Motorola | moto g play - 2024 | Moto G Play (2024) | Android 14 | 562 | 14 | 1 | 0 | 0 | 1 |
| Android | TCL | T613P | TCL 50 XL 5G | Android 14 | 550 | 14 | 0 | 0 | 0 | 0 |
| Android | Samsung | SM-S918U | Galaxy S23 Ultra | Android 16 | 549 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-A536U | Galaxy A53 5G | Android 16 | 542 | 16 | 1 | 0 | 1 | 1 |
| Android | Google | Pixel 6a | Pixel 6a | Android 16 | 534 | 16 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S938U | Galaxy S25 Ultra | Android 16 | 527 | 16 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone18,3 | iPhone 17 | iOS 26.4 | 519 | 26 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone11,8 | iPhone XR | iOS 18.6.2 | 514 | 18 | 1 | 1 | 1 | 1 |
| iOS | Apple | iPhone14,5 | iPhone 13 | iOS 26.2.1 | 498 | 26 | 1 | 1 | 1 | 1 |
| Android | Samsung | SM-S166V | Galaxy A16 5G | Android 15 | 478 | 15 | 1 | 0 | 1 | 1 |

… (258 more rows in the original file)

**Sheet: Data phone lists**

| Phone lists from the three services, May 5, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: device\_lists\_2026-05-05.xlsx, all rows. "Name used to match" drops the maker prefix or model code so that names agree with the rider report. |   |   |   |   |   |   |   |   |   |
| Service | Name as listed | Name used to match | Model code | OS version | Major OS | Device group | Location | Units | In U.S.? |
| DevicePier | iPhone 11 | iPhone 11 | iPhone12,1 | 17.7.2 | 17 |   | Columbus, US | 12 | Yes |
| DevicePier | iPhone 11 | iPhone 11 | iPhone12,1 | 18.5 | 18 |   | Columbus, US | 16 | Yes |
| DevicePier | iPhone 11 | iPhone 11 | iPhone12,1 | 26.2.1 | 26 |   | Ashburn, US | 11 | Yes |
| DevicePier | iPhone 11 Pro | iPhone 11 Pro | iPhone12,3 | 18.5 | 18 |   | Columbus, US | 7 | Yes |
| DevicePier | iPhone 11 Pro | iPhone 11 Pro | iPhone12,3 | 26.4 | 26 |   | Ashburn, US | 7 | Yes |
| DevicePier | iPhone 12 | iPhone 12 | iPhone13,2 | 17.6.1 | 17 |   | Ashburn, US | 13 | Yes |
| DevicePier | iPhone 12 | iPhone 12 | iPhone13,2 | 18.6.2 | 18 |   | Ashburn, US | 11 | Yes |
| DevicePier | iPhone 12 | iPhone 12 | iPhone13,2 | 26.3.1 | 26 |   | Columbus, US | 13 | Yes |
| DevicePier | iPhone 12 Pro | iPhone 12 Pro | iPhone13,3 | 26.3.1 | 26 |   | Ashburn, US | 2 | Yes |
| DevicePier | iPhone 12 mini | iPhone 12 mini | iPhone13,1 | 26.4 | 26 |   | Frankfurt, DE | 2 | No |
| DevicePier | iPhone 13 | iPhone 13 | iPhone14,5 | 17.7.2 | 17 |   | Ashburn, US | 14 | Yes |
| DevicePier | iPhone 13 | iPhone 13 | iPhone14,5 | 18.5 | 18 |   | Ashburn, US | 13 | Yes |
| DevicePier | iPhone 13 | iPhone 13 | iPhone14,5 | 26.3.1 | 26 |   | Columbus, US | 13 | Yes |
| DevicePier | iPhone 13 | iPhone 13 | iPhone14,5 | 26.4 | 26 |   | Frankfurt, DE | 9 | No |
| DevicePier | iPhone 13 Pro | iPhone 13 Pro | iPhone14,2 | 26.3.1 | 26 |   | Columbus, US | 6 | Yes |
| DevicePier | iPhone 13 Pro Max | iPhone 13 Pro Max | iPhone14,3 | 18.7.2 | 18 |   | Columbus, US | 8 | Yes |
| DevicePier | iPhone 13 Pro Max | iPhone 13 Pro Max | iPhone14,3 | 26.3.1 | 26 |   | Ashburn, US | 7 | Yes |
| DevicePier | iPhone 14 | iPhone 14 | iPhone14,7 | 17.6.1 | 17 |   | Ashburn, US | 11 | Yes |
| DevicePier | iPhone 14 | iPhone 14 | iPhone14,7 | 18.7.2 | 18 |   | Ashburn, US | 10 | Yes |
| DevicePier | iPhone 14 | iPhone 14 | iPhone14,7 | 26.3.1 | 26 |   | Columbus, US | 17 | Yes |
| DevicePier | iPhone 14 Plus | iPhone 14 Plus | iPhone14,8 | 26.4 | 26 |   | Columbus, US | 4 | Yes |
| DevicePier | iPhone 14 Pro | iPhone 14 Pro | iPhone15,2 | 18.7.2 | 18 |   | Columbus, US | 8 | Yes |
| DevicePier | iPhone 14 Pro | iPhone 14 Pro | iPhone15,2 | 26.2.1 | 26 |   | Columbus, US | 8 | Yes |
| DevicePier | iPhone 14 Pro Max | iPhone 14 Pro Max | iPhone15,3 | 26.3.1 | 26 |   | Columbus, US | 4 | Yes |
| DevicePier | iPhone 15 | iPhone 15 | iPhone15,4 | 17.7.2 | 17 |   | Columbus, US | 14 | Yes |
| DevicePier | iPhone 15 | iPhone 15 | iPhone15,4 | 18.7.2 | 18 |   | Ashburn, US | 11 | Yes |
| DevicePier | iPhone 15 | iPhone 15 | iPhone15,4 | 26.2.1 | 26 |   | Frankfurt, DE | 17 | No |
| DevicePier | iPhone 15 | iPhone 15 | iPhone15,4 | 26.3.1 | 26 |   | Columbus, US | 11 | Yes |
| DevicePier | iPhone 15 Plus | iPhone 15 Plus | iPhone15,5 | 26.4 | 26 |   | Ashburn, US | 5 | Yes |
| DevicePier | iPhone 15 Pro | iPhone 15 Pro | iPhone16,1 | 18.6.2 | 18 |   | Ashburn, US | 3 | Yes |
| DevicePier | iPhone 15 Pro | iPhone 15 Pro | iPhone16,1 | 26.4 | 26 |   | Columbus, US | 4 | Yes |
| DevicePier | iPhone 15 Pro Max | iPhone 15 Pro Max | iPhone16,2 | 18.6.2 | 18 |   | Columbus, US | 6 | Yes |
| DevicePier | iPhone 15 Pro Max | iPhone 15 Pro Max | iPhone16,2 | 26.2.1 | 26 |   | Columbus, US | 4 | Yes |
| DevicePier | iPhone 16 | iPhone 16 | iPhone17,3 | 18.6.2 | 18 |   | Columbus, US | 7 | Yes |
| DevicePier | iPhone 16 | iPhone 16 | iPhone17,3 | 26.3.1 | 26 |   | Frankfurt, DE | 12 | No |
| DevicePier | iPhone 16 | iPhone 16 | iPhone17,3 | 26.4 | 26 |   | Ashburn, US | 12 | Yes |
| DevicePier | iPhone 16 Pro | iPhone 16 Pro | iPhone17,1 | 18.7.2 | 18 |   | Ashburn, US | 5 | Yes |
| DevicePier | iPhone 16 Pro | iPhone 16 Pro | iPhone17,1 | 26.3.1 | 26 |   | Ashburn, US | 8 | Yes |
| DevicePier | iPhone 16 Pro Max | iPhone 16 Pro Max | iPhone17,2 | 26.4 | 26 |   | Columbus, US | 2 | Yes |
| DevicePier | iPhone 16e | iPhone 16e | iPhone17,5 | 26.2.1 | 26 |   | Ashburn, US | 6 | Yes |
| DevicePier | iPhone 17 | iPhone 17 | iPhone18,3 | 26.2.1 | 26 |   | Columbus, US | 5 | Yes |
| DevicePier | iPhone 17 Pro | iPhone 17 Pro | iPhone18,1 | 26.4 | 26 |   | Ashburn, US | 3 | Yes |
| DevicePier | iPhone 17 Pro Max | iPhone 17 Pro Max | iPhone18,2 | 26.4 | 26 |   | Columbus, US | 7 | Yes |
| DevicePier | iPhone 8 | iPhone 8 | iPhone10,1 | 16.7.12 | 16 |   | Ashburn, US | 3 | Yes |
| DevicePier | iPhone Air | iPhone Air | iPhone18,4 | 26.2.1 | 26 |   | Ashburn, US | 3 | Yes |
| DevicePier | iPhone SE (2nd generation) | iPhone SE (2nd generation) | iPhone12,8 | 18.6.2 | 18 |   | Columbus, US | 5 | Yes |
| DevicePier | iPhone SE (2nd generation) | iPhone SE (2nd generation) | iPhone12,8 | 26.3.1 | 26 |   | Frankfurt, DE | 2 | No |
| DevicePier | iPhone SE (3rd generation) | iPhone SE (3rd generation) | iPhone14,6 | 18.6.2 | 18 |   | Columbus, US | 8 | Yes |
| DevicePier | iPhone SE (3rd generation) | iPhone SE (3rd generation) | iPhone14,6 | 26.3.1 | 26 |   | Columbus, US | 5 | Yes |
| DevicePier | iPhone XR | iPhone XR | iPhone11,8 | 17.6.1 | 17 |   | Columbus, US | 6 | Yes |
| DevicePier | iPhone XR | iPhone XR | iPhone11,8 | 18.7.2 | 18 |   | Ashburn, US | 2 | Yes |
| DevicePier | iPhone XS | iPhone XS | iPhone11,2 | 18.5 | 18 |   | Ashburn, US | 4 | Yes |
| DevicePier | Fairphone 5 | Fairphone 5 | FP5 | 14 | 14 |   | Frankfurt, DE | 5 | No |
| DevicePier | Pixel 10 | Pixel 10 | Pixel 10 | 16 | 16 |   | Ashburn, US | 4 | Yes |
| DevicePier | Pixel 6a | Pixel 6a | Pixel 6a | 15 | 15 |   | Columbus, US | 3 | Yes |
| DevicePier | Pixel 6a | Pixel 6a | Pixel 6a | 16 | 16 |   | Ashburn, US | 5 | Yes |
| DevicePier | Pixel 7 | Pixel 7 | Pixel 7 | 15 | 15 |   | Ashburn, US | 2 | Yes |

… (226 more rows in the original file)

**Sheet: Data trial runs**

| Trial runs, April 13 to May 1, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: device\_service\_trial\_April\_2026.xlsx, sheet Runs, all 2,666 sessions. Columns O to Q are formulas. Cause comes from the table on the Reliability sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run ID | Service | Night | Started (Central) | Case | Platform | Phone | OS | Attempt | Queue (s) | Start (s) | Test (s) | Result | Message | Cause of failure | Total time (s) |
| 48211 | DevicePier | 1 | 2026-04-13 00:10 | KR-101 | Android | Galaxy A15 5G | 15 | 1 | 4 | 22 | 66 | passed |   |   | 92 |
| 48212 | DevicePier | 1 | 2026-04-13 00:10 | KR-101 | Android | Moto G Power 5G (2024) | 14 | 1 | 2 | 15 | 62 | passed |   |   | 79 |
| 48213 | DevicePier | 1 | 2026-04-13 00:11 | KR-101 | iOS | iPhone 13 | 26 | 1 | 2 | 19 | 63 | passed |   |   | 84 |
| 48214 | DevicePier | 1 | 2026-04-13 00:11 | KR-101 | iOS | iPhone 11 | 18 | 1 | 3 | 18 | 69 | passed |   |   | 90 |
| 48215 | DevicePier | 1 | 2026-04-13 00:12 | KR-103 | Android | Galaxy A15 5G | 15 | 1 | 2 | 25 | 47 | passed |   |   | 74 |
| 48216 | DevicePier | 1 | 2026-04-13 00:13 | KR-103 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 22 | 40 | passed |   |   | 63 |
| 48217 | DevicePier | 1 | 2026-04-13 00:14 | KR-103 | iOS | iPhone 13 | 26 | 1 | 2 | 21 | 47 | passed |   |   | 70 |
| 48218 | DevicePier | 1 | 2026-04-13 00:14 | KR-103 | iOS | iPhone 11 | 18 | 1 | 8 | 25 | 43 | passed |   |   | 76 |
| 48219 | DevicePier | 1 | 2026-04-13 00:15 | KR-104 | Android | Galaxy A15 5G | 15 | 1 | 16 | 19 | 69 | passed |   |   | 104 |
| 48220 | DevicePier | 1 | 2026-04-13 00:15 | KR-104 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 18 | 68 | passed |   |   | 87 |
| 48221 | DevicePier | 1 | 2026-04-13 00:16 | KR-104 | iOS | iPhone 13 | 26 | 1 | 1 | 24 | 67 | passed |   |   | 92 |
| 48222 | DevicePier | 1 | 2026-04-13 00:17 | KR-104 | iOS | iPhone 11 | 18 | 1 | 2 | 25 | 73 | passed |   |   | 100 |
| 48223 | DevicePier | 1 | 2026-04-13 00:18 | KR-107 | Android | Galaxy A15 5G | 15 | 1 | 1 | 17 | 136 | passed |   |   | 154 |
| 48224 | DevicePier | 1 | 2026-04-13 00:18 | KR-107 | Android | Moto G Power 5G (2024) | 14 | 1 | 2 | 18 | 133 | passed |   |   | 153 |
| 48225 | DevicePier | 1 | 2026-04-13 00:21 | KR-107 | iOS | iPhone 13 | 26 | 1 | 1 | 20 | 130 | passed |   |   | 151 |
| 48226 | DevicePier | 1 | 2026-04-13 00:21 | KR-107 | iOS | iPhone 11 | 18 | 1 | 1 | 22 | 138 | passed |   |   | 161 |
| 48227 | DevicePier | 1 | 2026-04-13 00:23 | KR-109 | Android | Galaxy A15 5G | 15 | 1 | 1 | 23 | 52 | passed |   |   | 76 |
| 48228 | DevicePier | 1 | 2026-04-13 00:24 | KR-109 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 22 | 54 | passed |   |   | 77 |
| 48229 | DevicePier | 1 | 2026-04-13 00:24 | KR-109 | iOS | iPhone 13 | 26 | 1 | 0 | 25 | 62 | passed |   |   | 87 |
| 48230 | DevicePier | 1 | 2026-04-13 00:25 | KR-109 | iOS | iPhone 11 | 18 | 1 | 4 | 24 | 63 | passed |   |   | 91 |
| 48231 | DevicePier | 1 | 2026-04-13 00:26 | KR-113 | Android | Galaxy A15 5G | 15 | 1 | 1 | 18 | 87 | passed |   |   | 106 |
| 48232 | DevicePier | 1 | 2026-04-13 00:26 | KR-113 | Android | Moto G Power 5G (2024) | 14 | 1 | 4 | 18 | 83 | passed |   |   | 105 |
| 48233 | DevicePier | 1 | 2026-04-13 00:28 | KR-113 | iOS | iPhone 13 | 26 | 1 | 1 | 29 | 85 | passed |   |   | 115 |
| 48234 | DevicePier | 1 | 2026-04-13 00:28 | KR-113 | iOS | iPhone 11 | 18 | 1 | 2 | 16 | 89 | passed |   |   | 107 |
| 48235 | DevicePier | 1 | 2026-04-13 00:30 | KR-121 | Android | Galaxy A15 5G | 15 | 1 | 1 | 21 | 74 | passed |   |   | 96 |
| 48236 | DevicePier | 1 | 2026-04-13 00:30 | KR-121 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 23 | 76 | passed |   |   | 100 |
| 48237 | DevicePier | 1 | 2026-04-13 00:31 | KR-121 | iOS | iPhone 13 | 26 | 1 | 1 | 20 | 85 | passed |   |   | 106 |
| 48238 | DevicePier | 1 | 2026-04-13 00:32 | KR-121 | iOS | iPhone 11 | 18 | 1 | 2 | 17 | 80 | passed |   |   | 99 |
| 48239 | DevicePier | 1 | 2026-04-13 00:33 | KR-122 | Android | Galaxy A15 5G | 15 | 1 | 1 | 13 | 127 | passed |   |   | 141 |
| 48240 | DevicePier | 1 | 2026-04-13 00:33 | KR-122 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 16 | 127 | passed |   |   | 144 |
| 48241 | DevicePier | 1 | 2026-04-13 00:36 | KR-122 | iOS | iPhone 13 | 26 | 1 | 3 | 21 | 123 | passed |   |   | 147 |
| 48242 | DevicePier | 1 | 2026-04-13 00:36 | KR-122 | iOS | iPhone 11 | 18 | 1 | 5 | 21 | 127 | passed |   |   | 153 |
| 48243 | DevicePier | 1 | 2026-04-13 00:38 | KR-123 | Android | Galaxy A15 5G | 15 | 1 | 5 | 24 | 83 | passed |   |   | 112 |
| 48244 | DevicePier | 1 | 2026-04-13 00:38 | KR-123 | Android | Moto G Power 5G (2024) | 14 | 1 | 3 | 17 | 79 | passed |   |   | 99 |
| 48245 | DevicePier | 1 | 2026-04-13 00:40 | KR-123 | iOS | iPhone 13 | 26 | 1 | 7 | 26 | 88 | passed |   |   | 121 |
| 48246 | DevicePier | 1 | 2026-04-13 00:40 | KR-123 | iOS | iPhone 11 | 18 | 1 | 1 | 22 | 92 | passed |   |   | 115 |
| 48247 | DevicePier | 1 | 2026-04-13 00:42 | KR-125 | Android | Galaxy A15 5G | 15 | 1 | 1 | 24 | 53 | passed |   |   | 78 |
| 48248 | DevicePier | 1 | 2026-04-13 00:42 | KR-125 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 19 | 50 | passed |   |   | 70 |
| 48249 | DevicePier | 1 | 2026-04-13 00:43 | KR-125 | iOS | iPhone 13 | 26 | 1 | 0 | 14 | 52 | passed |   |   | 66 |
| 48250 | DevicePier | 1 | 2026-04-13 00:43 | KR-125 | iOS | iPhone 11 | 18 | 1 | 0 | 21 | 53 | passed |   |   | 74 |
| 48251 | DevicePier | 1 | 2026-04-13 00:44 | KR-126 | Android | Galaxy A15 5G | 15 | 1 | 2 | 20 | 42 | passed |   |   | 64 |
| 48252 | DevicePier | 1 | 2026-04-13 00:45 | KR-126 | Android | Moto G Power 5G (2024) | 14 | 1 | 2 | 19 | 48 | passed |   |   | 69 |
| 48253 | DevicePier | 1 | 2026-04-13 00:46 | KR-126 | iOS | iPhone 13 | 26 | 1 | 1 | 15 | 48 | passed |   |   | 64 |
| 48254 | DevicePier | 1 | 2026-04-13 00:46 | KR-126 | iOS | iPhone 11 | 18 | 1 | 6 | 15 | 51 | passed |   |   | 72 |
| 48255 | DevicePier | 1 | 2026-04-13 00:47 | KR-127 | Android | Galaxy A15 5G | 15 | 1 | 0 | 21 | 118 | passed |   |   | 139 |
| 48256 | DevicePier | 1 | 2026-04-13 00:47 | KR-127 | Android | Moto G Power 5G (2024) | 14 | 1 | 6 | 23 | 104 | passed |   |   | 133 |
| 48257 | DevicePier | 1 | 2026-04-13 00:49 | KR-127 | iOS | iPhone 13 | 26 | 1 | 0 | 16 | 104 | passed |   |   | 120 |
| 48258 | DevicePier | 1 | 2026-04-13 00:49 | KR-127 | iOS | iPhone 11 | 18 | 1 | 3 | 22 | 116 | passed |   |   | 141 |
| 48259 | DevicePier | 1 | 2026-04-13 00:51 | KR-130 | Android | Galaxy A15 5G | 15 | 1 | 1 | 21 | 65 | passed |   |   | 87 |
| 48260 | DevicePier | 1 | 2026-04-13 00:52 | KR-130 | Android | Moto G Power 5G (2024) | 14 | 1 | 0 | 22 | 70 | passed |   |   | 92 |
| 48261 | DevicePier | 1 | 2026-04-13 00:52 | KR-130 | iOS | iPhone 13 | 26 | 1 | 4 | 23 | 73 | passed |   |   | 100 |
| 48262 | DevicePier | 1 | 2026-04-13 00:53 | KR-130 | iOS | iPhone 11 | 18 | 1 | 1 | 20 | 71 | passed |   |   | 92 |
| 48263 | DevicePier | 1 | 2026-04-13 00:54 | KR-133 | Android | Galaxy A15 5G | 15 | 1 | 1 | 19 | 84 | passed |   |   | 104 |
| 48264 | DevicePier | 1 | 2026-04-13 00:55 | KR-133 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 26 | 88 | passed |   |   | 115 |
| 48265 | DevicePier | 1 | 2026-04-13 00:56 | KR-133 | iOS | iPhone 13 | 26 | 1 | 2 | 21 | 84 | passed |   |   | 107 |
| 48266 | DevicePier | 1 | 2026-04-13 00:57 | KR-133 | iOS | iPhone 11 | 18 | 1 | 1 | 17 | 89 | passed |   |   | 107 |
| 48267 | DevicePier | 1 | 2026-04-13 00:58 | KR-134 | Android | Galaxy A15 5G | 15 | 1 | 2 | 19 | 58 | passed |   |   | 79 |

… (2,609 more rows and more columns in the original file)

**Sheet: Data cases**

| KVT Ride suite cases |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: KVT\_Ride\_regression\_suite\_inventory.xlsx, sheet Cases, all 127 cases (review date and owner left out). |   |   |   |   |   |   |   |   |
| Case | Area | Title | Platforms | Run type | Phone feature | Bench avg, Android (s) | Bench avg, iOS (s) | In trial set |
| KR-101 | Account and sign-in | Create account with email and verification code | Android, iOS | Nightly |   | 60 | 66 | Y |
| KR-102 | Account and sign-in | Create account with an email already registered | Android, iOS | Nightly |   | 40 | 43 |   |
| KR-103 | Account and sign-in | Sign in with valid password | Android, iOS | Nightly |   | 41 | 42 | Y |
| KR-104 | Account and sign-in | Sign in with wrong password, lockout after five tries | Android, iOS | Nightly |   | 65 | 67 | Y |
| KR-105 | Account and sign-in | Sign in with Face ID | iOS | Nightly | biometric |   | 55 |   |
| KR-106 | Account and sign-in | Sign in with fingerprint | Android | Nightly | biometric | 45 |   |   |
| KR-107 | Account and sign-in | Biometric prompt cancelled, falls back to password | Android, iOS | Nightly | biometric | 124 | 132 | Y |
| KR-108 | Account and sign-in | Reset password from emailed link | Android, iOS | Nightly |   | 90 | 94 |   |
| KR-109 | Account and sign-in | Sign out clears active ticket from memory | Android, iOS | Nightly |   | 50 | 56 | Y |
| KR-110 | Account and sign-in | Session expiry after 30 days returns to sign-in | Android, iOS | Nightly |   | 44 | 48 |   |
| KR-111 | Account and sign-in | Change email address, old address notified | Android, iOS | Nightly |   | 58 | 60 |   |
| KR-112 | Account and sign-in | Delete account with unused tickets on file | Android, iOS | Manual |   |   |   |   |
| KR-113 | Account and sign-in | Sign in on second phone moves tickets | Android, iOS | Nightly |   | 81 | 86 | Y |
| KR-121 | Ticket purchase | Buy single adult ride, stored card | Android, iOS | Nightly |   | 74 | 78 | Y |
| KR-122 | Ticket purchase | Buy single reduced-fare ride | Android, iOS | Nightly |   | 118 | 124 | Y |
| KR-123 | Ticket purchase | Buy day pass | Android, iOS | Nightly |   | 74 | 84 | Y |
| KR-124 | Ticket purchase | Buy 7-day pass | Android, iOS | Nightly |   | 82 | 93 |   |
| KR-125 | Ticket purchase | Buy 31-day pass | Android, iOS | Nightly |   | 47 | 52 | Y |
| KR-126 | Ticket purchase | Buy 10-ride bundle | Android, iOS | Nightly |   | 46 | 47 | Y |
| KR-127 | Ticket purchase | Buy mixed basket, adult and youth | Android, iOS | Nightly |   | 102 | 111 | Y |
| KR-128 | Ticket purchase | Basket limit of ten tickets enforced | Android, iOS | Nightly |   | 93 | 102 |   |
| KR-129 | Ticket purchase | Remove item from basket updates total | Android, iOS | Nightly |   | 77 | 83 |   |
| KR-130 | Ticket purchase | Transfer price applied within 90 minutes | Android, iOS | Nightly | location | 65 | 67 | Y |
| KR-131 | Ticket purchase | Campus zone free fare for university ID holders | Android, iOS | Nightly | location | 94 | 107 |   |
| KR-132 | Ticket purchase | Saturday service fare table loads | Android, iOS | Nightly |   | 88 | 94 |   |
| KR-133 | Ticket purchase | Fare change takes effect at service-day rollover | Android, iOS | Nightly |   | 75 | 81 | Y |
| KR-134 | Ticket purchase | Promo code accepted, single use | Android, iOS | Nightly |   | 55 | 56 | Y |
| KR-135 | Ticket purchase | Promo code expired | Android, iOS | Nightly |   | 81 | 85 |   |
| KR-136 | Ticket purchase | Purchase interrupted by incoming call | Android, iOS | Manual |   |   |   |   |
| KR-137 | Ticket purchase | Purchase interrupted by app switch | Android, iOS | Nightly |   | 44 | 48 | Y |
| KR-138 | Ticket purchase | Double tap on Pay creates one order | Android, iOS | Nightly |   | 90 | 97 | Y |
| KR-141 | Payment | Add card, valid Visa test number | Android, iOS | Nightly |   | 34 | 39 | Y |
| KR-142 | Payment | Add card, failed postal code check | Android, iOS | Nightly |   | 53 | 56 | Y |
| KR-143 | Payment | Add card by camera scan | Android, iOS | Nightly | camera | 61 | 66 |   |
| KR-144 | Payment | Declined card shows bank message | Android, iOS | Nightly |   | 63 | 69 | Y |
| KR-145 | Payment | Remove stored card | Android, iOS | Nightly |   | 70 | 77 |   |
| KR-146 | Payment | Set default card | Android, iOS | Nightly |   | 90 | 96 |   |
| KR-147 | Payment | Pay with Apple Pay sandbox | iOS | Nightly | biometric |   | 38 |   |
| KR-148 | Payment | Pay with Google Pay sandbox | Android | Nightly | biometric | 50 |   |   |
| KR-149 | Payment | Apple Pay sheet dismissed | iOS | Nightly | biometric |   | 52 |   |
| KR-150 | Payment | Google Pay sheet dismissed | Android | Nightly | biometric | 48 |   |   |
| KR-151 | Payment | Pay from stored value balance | Android, iOS | Nightly |   | 73 | 77 | Y |
| KR-152 | Payment | Stored value top-up at minimum and maximum | Android, iOS | Nightly |   | 59 | 61 |   |
| KR-153 | Payment | Split payment, stored value and card | Android, iOS | Nightly |   | 66 | 67 |   |
| KR-154 | Payment | Card gateway timeout, order not created | Android, iOS | Nightly | network | 66 | 70 | Y |
| KR-155 | Payment | Legacy PayPal checkout | Android, iOS | Retired |   |   |   |   |
| KR-161 | Active ticket | Activate single ride, 90-minute timer starts | Android, iOS | Nightly |   | 69 | 75 | Y |
| KR-162 | Active ticket | Active ticket animation runs and color of the day matches | Android, iOS | Manual |   |   |   |   |
| KR-163 | Active ticket | Screen brightness raised on active ticket | Android, iOS | Weekly |   | 79 | 84 |   |
| KR-164 | Active ticket | Timer correct after phone clock moved back | Android, iOS | Nightly |   | 74 | 78 |   |
| KR-165 | Active ticket | Timer correct after restart of app | Android, iOS | Nightly |   | 30 | 34 | Y |
| KR-166 | Active ticket | Activate two tickets for a companion | Android, iOS | Nightly |   | 136 | 142 | Y |
| KR-167 | Active ticket | Expired ticket moves to history | Android, iOS | Nightly |   | 69 | 71 | Y |
| KR-168 | Active ticket | Day pass expires at 3:00 a.m. service-day end | Android, iOS | Nightly |   | 47 | 49 | Y |
| KR-169 | Active ticket | Screenshot of active ticket blocked | Android | Nightly |   | 42 |   |   |
| KR-170 | Active ticket | Screen recording hides code | iOS | Nightly |   |   | 65 |   |
| KR-171 | Active ticket | Add ticket to Apple Wallet | iOS | Manual |   |   |   |   |

… (70 more rows in the original file)

## TO7\_Device\_Testing\_Evaluation\_Report.docx

[Open the file](output/TO7_Device_Testing_Evaluation_Report.docx) · Word document, 43 KB

**To:** Kevin Drummond, Procurement Officer, Kishwaukee Valley Transit District

**From:** Adaeze Moreno, QA Analyst, Halsted Fare Systems

**Copy:** Beatriz Nunez, Mobility Technology Manager

**Date:** May 22, 2026

**Subject:** Task Order 7, recommended service and order details

#### 1. Recommendation

Buy the **DevicePier Team plan with five sessions** for July 1, 2026 to June 30, 2027. The first-year price is **\$15,000.00** before tax, \$1,000 under the limit of \$16,000. DevicePier meets all six mandatory requirements and scored 92.2 points out of 100. Handrail also meets them and scored 75.2. Tapfield would cost \$23,806, so it fails the cost limit and receives no points.

Please do not issue the purchase order yet. DevicePier’s quote differs from the District’s standard terms on renewal, payment and loss of funding. Section 5 lists what to settle, and the dates that keep the July 1 start.

**Table 1. What to order: DevicePier quote DP-26-04417, May 4, 2026, valid to June 30, 2026**

| **Item to order**                                                               | **Quantity** | **Unit price** | **First year**  |
|---------------------------------------------------------------------------------|--------------|----------------|-----------------|
| Team plan, parallel session, 12 months                                          | 5            | \$2,760.00     | \$13,800.00     |
| Platform fee, per organization, 12 months                                       | 1            | \$1,200.00     | \$1,200.00      |
| Onboarding, two remote sessions (list price \$750, waived on orders by June 30) | 1            | \$0.00         | \$0.00          |
| **Total before tax**                                                            |              |                | **\$15,000.00** |

**Provider:** DevicePier, Inc., 410 Nationwide Row, Columbus, OH. Account manager: Pedro Ruiz.

**Options:** none to add. The plan includes up to ten named users (we need six) and single sign-on, which lets staff use their work login.

**Quantity:** order exactly five sessions. Four would leave only 4% of the nightly window free, where 15% is required. Six would cost \$17,760, over the limit. The quote is already for five, so no new quote is needed. Our 20 hours a month of hands-on testing is done in the daytime on the same five sessions, at no extra charge.

#### 2. What is being bought, and how much of it

The service keeps real phones in its own buildings and lets our software run the KVT Ride tests on them over the internet. A **session** is the use of one phone at a time. It works like a checkout lane: more sessions mean more tests side by side, and an earlier finish.

Each weeknight, 606 tests must run between 12:00 and 4:30 a.m. That is 270 minutes, of which 15% must stay free for repeats and delays. The quotes were requested at five sessions before we knew how long each service takes. Table 2 uses the times measured in the April trial to set the number each service needs, and what it would then cost.

**Table 2. Size and first-year cost, before tax**

|                                        | **DevicePier** | **Handrail** | **Tapfield** |
|----------------------------------------|----------------|--------------|--------------|
| Average time for one test              | 1 min 42 sec   | 2 min 30 sec | 2 min 10 sec |
| Sessions needed                        | 5              | 7            | 6            |
| Share of the window left free          | 23%            | 20%          | 19%          |
| Price as quoted                        | \$15,000       | \$8,700      | \$7,800      |
| **First-year cost at the size needed** | **\$15,000**   | **\$13,020** | **\$23,806** |

- **Handrail** needs seven sessions at \$1,620 each (\$11,340). It also needs its Extended phone group (\$1,500), because its basic group covers only 61.4% of rider use and lacks one of our six nightly phones. A sixth user adds \$180.

- **Tapfield** charges by the minute. We would use about 420,000 minutes in the year. Its largest bundle holds 240,000 for \$13,900, and the other 180,000 would cost about \$9,906.

#### 3. Mandatory requirements

A service must meet all six at the size in Table 2. DevicePier and Handrail do. Tapfield misses M6 by \$7,806, and would still miss it by \$7,167 if no test ever had to be repeated.

**Table 3. Results on the mandatory requirements**

| **Requirement**                                                                                          | **DevicePier**                            | **Handrail**                         | **Tapfield**                                  |
|----------------------------------------------------------------------------------------------------------|-------------------------------------------|--------------------------------------|-----------------------------------------------|
| **M1.** Real phones, iPhone and Android                                                                  | Met                                       | Met                                  | Met                                           |
| **M2.** Phones cover at least 75% of rider use                                                           | Met: 90.0%                                | Met: 80.8%, with the Extended group  | Met: 80.6%                                    |
| **M3.** Nightly run fits with 15% of the window free                                                     | Met: 23% free                             | Met: 20% free                        | Met: 19% free                                 |
| **M4.** QR scanning can be tested with a supplied image                                                  | Met                                       | Met, after a change to our test code | Met                                           |
| **M5.** Data stored in the U.S.; independent security report (SOC 2 Type II) issued May 1, 2025 or later | Met: Ohio and Virginia; February 20, 2026 | Met: Nevada; September 12, 2025      | Met: its us-central region; November 18, 2025 |
| **M6.** First-year cost \$16,000 or less                                                                 | Met: \$15,000                             | Met: \$13,020                        | **Not met:** \$23,806, over by \$7,806        |
| **Meets all six**                                                                                        | **Yes**                                   | **Yes**                              | **No**                                        |

The quotes and the trial support M1, M4 and M5. Tapfield does not name its us-central site; we took it to be in the United States.

#### 4. Points

**Table 4. Points under Attachment B (Tapfield is not scored)**

| **Criterion**              | **Maximum** | **DevicePier** | **Handrail** | **Reason for the difference**                                                       |
|----------------------------|-------------|----------------|--------------|-------------------------------------------------------------------------------------|
| Rider phone coverage       | 25          | 22.5           | 20.2         | 90.0% of rider use against 80.8%                                                    |
| Reliability in trial       | 20          | 20.0           | 10.0         | Failures caused by the service: 5 of 840 tests (0.6%) against 20 of 840 (2.4%)      |
| Fit with the app and tests | 20          | 18.0           | 14.0         | DevicePier falls short on one of four items, Handrail on three (Table 5)            |
| First-year cost            | 25          | 21.7           | 25.0         | \$15,000 against \$13,020, the lowest cost that qualifies                           |
| Support and administration | 10          | 10.0           | 6.0          | DevicePier’s support is staffed during the nightly run; Handrail’s is not (Table 5) |
| **Total**                  | **100**     | **92.2**       | **75.2**     |                                                                                     |

**Table 5. How the fit and support points were given**

| **Item, 5 points each**                                    | **DevicePier**                                                   | **Handrail**                                                         |
|------------------------------------------------------------|------------------------------------------------------------------|----------------------------------------------------------------------|
| Fit: runs our existing tests                               | **5.** Only connection settings change                           | **3.** Shared test code must change                                  |
| Fit: fingerprint or face sign-in, and phone location       | **5.** All work                                                  | **3.** No fingerprint on Android                                     |
| Fit: no connection and slow connection                     | **5.** Both work                                                 | **3.** No connection needs a workaround                              |
| Fit: screen readers for blind riders, in hands-on sessions | **3.** Works on Android, not on iPhone                           | **5.** Works on both                                                 |
| Support                                                    | **5.** Staffed 24 hours on weekdays; outage reply within 2 hours | **3.** Weekday business hours, Pacific time; reply next business day |
| Single sign-on                                             | **5.** Included                                                  | **3.** \$900 a year extra                                            |

##### Why DevicePier over Handrail

Handrail costs \$1,980 less and its quote already matches the District’s three standard terms. We still recommend DevicePier, for these reasons:

- **It failed less often.** Handrail’s own faults stopped about one test in 42, against one in 168 for DevicePier. Each one is a result someone has to check in the morning.

- **It can test fingerprint sign-in on Android.** Handrail cannot. Its run skips that step and uses a password, so a fault in fingerprint sign-in would go unseen.

- **It runs our tests as they are.** Handrail needs changes to our shared test code, and a workaround on both kinds of phone to test the app with no connection.

- **Help is available while the run is on.** DevicePier replies to an outage within 2 hours. Handrail’s support is closed overnight and replies the next business day.

The result is not close. If Handrail were given full marks for reliability, DevicePier would still lead by 7 points.

Handrail has one feature DevicePier lacks: it can run VoiceOver, the iPhone’s built-in screen reader, in hands-on sessions. Our two VoiceOver tests are done by hand and will stay on the iPhones in our office.

##### Why not Tapfield

Tapfield’s \$7,800 quote is the lowest of the three, but it buys less than a third of the minutes we would use. Its round-the-clock support is the best on offer. Cost is the only requirement it fails.

#### 5. To settle with DevicePier before signing

**Table 6. Open points**

| **Point**                      | **What the quote says**                                                                       | **What to do**                                                                                                                                                           |
|--------------------------------|-----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Renewal**                 | Renews for 12 months, at up to 7% more, unless stopped                                        | District terms: no automatic renewal. Check “Do not renew” on the order form and repeat it on the purchase order.                                                        |
| **2. Payment**                 | Full year invoiced at the start, due in 30 days                                               | District terms: 45 days. Put this in the District’s addendum.                                                                                                            |
| **3. Loss of funding**         | Nothing on this. Fees are not refunded once the term starts                                   | District terms: the District may end the agreement if its board does not appropriate funds. Put this in the addendum, and have it say what happens to fees already paid. |
| **4. Security report**         | Copy available under a confidentiality agreement                                              | We have only the quote’s word for the report. Ask for it and confirm its date and findings.                                                                              |
| **5. U.S. phones and storage** | Data for “U.S. accounts” stays in Ohio and Virginia. The plan also includes phones in Germany | Get written confirmation that ours is a U.S. account and that our tests can be limited to the Ohio and Virginia phones.                                                  |
| **6. Order form and tax**      | Order form to be returned with the purchase order number. Prices are before tax               | The form was not with the quote, so ask Mr. Ruiz for it. Send the District’s tax exemption certificate with the order.                                                   |

Points 1 to 3 are the differences from the District’s standard terms. DevicePier asks for ten business days to review an addendum, which sets these dates:

- **By Friday, June 5:** send the addendum and the requests in points 4 to 6. A ten-day review would end about June 22, allowing for the June 19 holiday.

- **By Friday, June 26:** send the purchase order and order form. DevicePier opens accounts within two business days.

- **Tuesday, June 30:** last day for the quote and the onboarding waiver. An order after that would add \$750, making \$15,750, if DevicePier still honored its other prices.

If DevicePier will not accept the District’s terms, Handrail is the fallback. Ask it for a new quote for seven sessions, the Extended device group and one additional user: \$13,020 at its listed prices, which are good through July 3.

#### 6. What the recommendation rests on

- The trial ran two sessions at a time on four of our six nightly phones. We have assumed that five sessions, and the other two phones, will run at the same speed. The run is expected to finish at about 3:27 a.m., so it could slow by about 11% and still meet the 15% rule. We should check this in the first week of July.

- Phone coverage uses the list DevicePier supplied on May 5. All six nightly phones were on it in the U.S., but such lists change.

- The \$1,000 left under the limit will not pay for a sixth session for a full year. Sessions can be added during the year but not reduced. The five can carry about 670 tests a night, against 606 today.

- Failures caused by the KVT Ride app, our test scripts or our own server were not counted against any service. That includes our server outage on April 22, during Handrail’s trial.

The calculations are in the accompanying workbook, TO7_Device_Testing_Evaluation_Figures.xlsx.
