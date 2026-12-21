# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Wexbury\_outage\_checks.xlsx

[Open the file](output/Wexbury_outage_checks.xlsx) · Excel workbook, 501 KB

**Sheet: Read me**

| Wexbury WPCF: treatment capacity with tanks down |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ticket ENG-26-0417. Checks to ES-07 Revision 3. Goes with the memo to Melissa Hayes. |   |   |   |   |   |   |
| Where the working sequence stands now |   |   |   |   |   |   |
| Outage | Start | Last day out | Worst check | Result | Controlled by | What it means |
| AT-1 | 2026-11-30 | 2027-01-31 | 1.5712 | FAIL | Clarifier solids | Gives up nitrogen treatment in winter only |
| AT-2 | 2027-05-17 | 2027-07-18 | 0.9818 | TIGHT | Groundwater | Works, little room |
| AT-3 | 2027-07-19 | 2027-09-19 | 0.9589 | TIGHT | Groundwater | Works, little room |
| C-1 | 2027-09-20 | 2027-10-24 | 0.9453 | TIGHT | Clarifier solids | Works, little room |
| Final commissioning | 2027-10-25 | 2027-12-05 | 26 days before the grant deadline |   |   |   |
| Days with two units down | 0 |   | Budget for the winter outage |   | 137994 |   |
| To try other dates |   |   |   |   |   |   |
| 1. Go to "Sequence" and type over the yellow start dates in the top table. Durations are there too, but they are agreed. |   |   |   |   |   |   |
| 2. Read the result on that tab. All three things must hold: no outage marked "Ruled out", every schedule rule "OK", and the days in hand still positive. |   |   |   |   |   |   |
| 3. "Windows" shows which half-months are open for each unit. They shift if you change the order, because a tank that is not yet converted still has the old diffusers. |   |   |   |   |   |   |
| 4. The issued dates stay in the grey column on the right of "Sequence", so you can get back to them. |   |   |   |   |   |   |
| Tabs |   |   |   |   |   |   |
| Sequence | Dates, result for each outage, schedule rules. Recommended and Brayton-Kell rev 0. |   |   |   |   |   |
| Windows | One-page view of when each unit can be down. |   |   |   |   |   |
| Checks | Every ES-07 check, every half-month from November 2026 to December 2027, each outage. Workings to the right, with the effect of losing one more clarifier. |   |   |   |   |   |
| Checks B-K | The same for Brayton-Kell rev 0. |   |   |   |   |   |
| Winter cost | Credits, premium, expected ammonia and the toxicity test. |   |   |   |   |   |
| Field check | June 2025 and February-March 2025, and how well the formulas match the plant. |   |   |   |   |   |
| Conditions | Planning flow, load, temperature, SVI and groundwater for each half-month. |   |   |   |   |   |
| Inputs | Coefficients, tank data, prices and the source of each. |   |   |   |   |   |
| Daily data, Groundwater | The plant record the planning conditions come from. |   |   |   |   |   |
| Colors |   |   |   |   |   |   |
| Input you can change |   |   |   |   |   |   |
| 90% of limit or less |   |   |   |   |   |   |
| 90 to 100%: tight |   |   |   |   |   |   |
| Over 100%: fails |   |   |   |   |   |   |
| Fails, winter nitrogen only | Used on "Windows" |   |   |   |   |   |

**Sheet: Sequence**

| Outage sequence |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a yellow start date and every check, window and cost in the workbook recalculates. Monday, isolation day, to the last day before handback, as in Brayton-Kell rev 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working sequence (loaded with the recommended dates) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outage | Days | Start | Last day out | Nitrification (MLSS needed) | Clarifier overflow | Clarifier solids | Blowers | Diffusers | Alkalinity feed | Ground-water | Worst check | Result | Controlled by | In half-month | What it means |
| AT-1 | 63 | 2026-11-30 | 2027-01-31 | 1.2041 | 0.7635 | 1.5712 | 0.7492 | 1.0217 | 0.4237 | 0.9545 | 1.5712 | FAIL | Clarifier solids | Jan 16-31, 2027 | Gives up nitrogen treatment in winter only |
| AT-2 | 63 | 2027-05-17 | 2027-07-18 | 0.7573 | 0.6229 | 0.8228 | 0.587 | 0.8954 | 0.839 | 0.9818 | 0.9818 | TIGHT | Groundwater | May 16-31, 2027 | Works, little room |
| AT-3 | 63 | 2027-07-19 | 2027-09-19 | 0.8593 | 0.5827 | 0.8389 | 0.6115 | 0.6088 | 0.7132 | 0.9589 | 0.9589 | TIGHT | Groundwater | Jul 16-31, 2027 | Works, little room |
| C-1 | 35 | 2027-09-20 | 2027-10-24 | 0.7004 | 0.874 | 0.9453 | 0.6397 | 0.3775 | 0.3878 | see note | 0.9453 | TIGHT | Clarifier solids | Oct 16-31, 2027 | Works, little room |
| Final commissioning | 42 | 2027-10-25 | 2027-12-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| Schedule rules |   |   |   |   | Cost of the working sequence |   |   |   |   |   |   |   |   |   |   |
| Days with two units down (ES-07 allows none) |   | 0 | OK |   | Winter premium |   |   |   | 70000 |   |   |   |   |   |   |
| First outage starts |   | 2026-11-30 | OK |   | Nitrogen credits, if nitrification is lost completely |   |   |   | 67994.2 |   |   |   |   |   |   |
| Commissioning starts after the last outage (days between) |   | 0 | OK |   | Total to budget |   |   |   | 137994 |   |   |   |   |   |   |
| Commissioning finishes |   | 2027-12-05 | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Days in hand before the grant deadline |   | 26 | OK |   | C-1 groundwater: there is no C-1 structural drawing in the folder, so uplift on the empty clarifier is not checked. See the memo. |   |   |   |   |   |   |   |   |   |   |
| Outage days that fall outside the half-months checked |   | 0 | OK |   | Check percentages are the worst half-month each outage touches. 90% or less passes, 90 to 100% is tight, over 100% fails (ES-07 section 7). |   |   |   |   |   |   |   |   |   |   |
| Brayton-Kell rev 0, March 27, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outage | Days | Start | Last day out | Nitrification (MLSS needed) | Clarifier overflow | Clarifier solids | Blowers | Diffusers | Alkalinity feed | Ground-water | Worst check | Result | Controlled by | In half-month | What it means |
| AT-1 | 63 | 2027-05-03 | 2027-07-04 | 0.8616 | 0.7736 | 1.1751 | 0.5574 | 0.9012 | 0.839 | 1.0545 | 1.1751 | FAIL | Clarifier solids | May 1-15, 2027 | Ruled out |
| AT-2 | 63 | 2027-07-05 | 2027-09-05 | 0.6117 | 0.859 | 0.7774 | 0.579 | 0.4841 | 0.839 | 0.86 | 0.86 | PASS | Groundwater | Jul 1-15, 2027 | Two units down: not allowed |
| AT-3 | 63 | 2027-03-01 | 2027-05-02 | 1.5296 | 0.9644 | 2.7709 | 0.6432 | 1.0525 | 0.4847 | 1.3167 | 2.7709 | FAIL | Clarifier solids | Apr 1-15, 2027 | Ruled out |
| C-1 | 35 | 2027-08-02 | 2027-09-05 | 0.6117 | 0.859 | 0.7774 | 0.579 | 0.4841 | 0.7132 | see note | 0.859 | PASS | Clarifier overflow | Sep 1-15, 2027 | Two units down: not allowed |
| Final commissioning | 42 | 2027-09-06 | 2027-10-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| Schedule rules |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days with two units down (ES-07 allows none) |   | 35 | NOT ALLOWED |   |   |   |   |   |   |   |   |   |   |   |   |
| First outage starts |   | 2027-03-01 | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Commissioning starts after the last outage (days between) |   | 0 | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Commissioning finishes |   | 2027-10-17 | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Days in hand before the grant deadline |   | 75 | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Outage days that fall outside the half-months checked |   | 0 | OK |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Windows**

| When each unit can be down |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Worst check in each half-month for the working sequence. "●" marks half-months the working sequence uses. New diffusers count only in tanks already converted when that outage starts. |   |   |   |   |   |   |   |   |
| Half-month | AT-1 | Controlled by | AT-2 | Controlled by | AT-3 | Controlled by | C-1 | Controlled by |
| Nov 16-30, 2026 | 1.2192 | ● Clarifier solids | 1.2192 | Clarifier solids | 1.463 | Clarifier solids | 1.1582 | Clarifier solids |
| Dec 1-15, 2026 | 1.2699 | ● Clarifier solids | 1.2699 | Clarifier solids | 1.5239 | Clarifier solids | 1.2089 | Clarifier solids |
| Dec 16-31, 2026 | 1.254 | ● Clarifier solids | 1.254 | Clarifier solids | 1.5047 | Clarifier solids | 1.1886 | Clarifier solids |
| Jan 1-15, 2027 | 1.4412 | ● Clarifier solids | 1.4412 | Clarifier solids | 1.7294 | Clarifier solids | 1.3646 | Clarifier solids |
| Jan 16-31, 2027 | 1.5712 | ● Clarifier solids | 1.5712 | Clarifier solids | 1.8855 | Clarifier solids | 1.4926 | Clarifier solids |
| Feb 1-15, 2027 | 1.7835 | Clarifier solids | 1.7835 | Clarifier solids | 2.1401 | Clarifier solids | 1.6978 | Clarifier solids |
| Feb 16-28, 2027 | 1.9982 | Clarifier solids | 1.9982 | Clarifier solids | 2.3978 | Clarifier solids | 1.9133 | Clarifier solids |
| Mar 1-15, 2027 | 2.1422 | Clarifier solids | 2.1422 | Clarifier solids | 2.5706 | Clarifier solids | 2.0686 | Clarifier solids |
| Mar 16-31, 2027 | 2.1761 | Clarifier solids | 2.1761 | Clarifier solids | 2.6113 | Clarifier solids | 2.1076 | Clarifier solids |
| Apr 1-15, 2027 | 2.309 | Clarifier solids | 2.309 | Clarifier solids | 2.7709 | Clarifier solids | 2.2331 | Clarifier solids |
| Apr 16-30, 2027 | 1.7493 | Clarifier solids | 1.7493 | Clarifier solids | 2.0992 | Clarifier solids | 1.6838 | Clarifier solids |
| May 1-15, 2027 | 1.1751 | Clarifier solids | 1.1751 | Clarifier solids | 1.4101 | Clarifier solids | 1.1603 | Clarifier overflow |
| May 16-31, 2027 | 0.9818 | Groundwater | 0.9818 | ● Groundwater | 1.1444 | Groundwater | 0.9343 | Clarifier overflow |
| Jun 1-15, 2027 | 0.9218 | Groundwater | 0.9218 | ● Groundwater | 1.0711 | Groundwater | 0.8891 | Clarifier overflow |
| Jun 16-30, 2027 | 0.89 | Groundwater | 0.89 | ● Groundwater | 1.0322 | Groundwater | 0.874 | Clarifier overflow |
| Jul 1-15, 2027 | 0.9012 | Diffusers | 0.8954 | ● Diffusers | 0.9956 | Groundwater | 0.859 | Clarifier overflow |
| Jul 16-31, 2027 | 0.8985 | Diffusers | 0.8928 | ● Diffusers | 0.9589 | ● Groundwater | 0.8439 | Clarifier overflow |
| Aug 1-15, 2027 | 0.9038 | Diffusers | 0.8979 | Diffusers | 0.9178 | ● Groundwater | 0.8288 | Clarifier overflow |
| Aug 16-31, 2027 | 0.9886 | Diffusers | 0.9822 | Diffusers | 0.8933 | ● Groundwater | 0.8439 | Clarifier overflow |
| Sep 1-15, 2027 | 1.0792 | Diffusers | 1.0723 | Diffusers | 0.8722 | ● Groundwater | 0.859 | Clarifier overflow |
| Sep 16-30, 2027 | 1.1397 | Diffusers | 1.1324 | Diffusers | 0.8644 | ● Groundwater | 0.874 | ● Clarifier overflow |
| Oct 1-15, 2027 | 1.1708 | Diffusers | 1.1632 | Diffusers | 1.0308 | MLSS ceiling | 0.874 | ● Clarifier overflow |
| Oct 16-31, 2027 | 1.1923 | Diffusers | 1.1846 | Diffusers | 1.2186 | Clarifier solids | 0.9453 | ● Clarifier solids |
| Nov 1-15, 2027 | 1.1488 | Clarifier solids | 1.1488 | Clarifier solids | 1.3785 | Clarifier solids | 1.0877 | Clarifier solids |
| Nov 16-30, 2027 | 1.3118 | Clarifier solids | 1.3118 | Clarifier solids | 1.5742 | Clarifier solids | 1.2462 | Clarifier solids |
| Dec 1-15, 2027 | 1.2699 | Clarifier solids | 1.2699 | Clarifier solids | 1.5239 | Clarifier solids | 1.2089 | Clarifier solids |
| Dec 16-31, 2027 | 1.254 | Clarifier solids | 1.254 | Clarifier solids | 1.5047 | Clarifier solids | 1.1886 | Clarifier solids |
| Green: 90% of limit or less. Amber: 90 to 100%. Purple: over 100%, but only winter nitrogen treatment is given up. Red: over 100%, and a permit limit or a structure is at risk. |   |   |   |   |   |   |   |   |
| C-1 has no groundwater check because the folder has no C-1 structural drawing. |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks by half-month: working sequence |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block takes one unit out for every half-month, whether or not the sequence does. Percent of limit: 90% or less passes, 90 to 100% tight, over 100% fails. Workings are to the right of column Q. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit out | Half-month | From | To | Days out in the sequence | Nitrification: MLSS needed | Clarifier overflow | Clarifier solids | Blowers | Diffusers | Alkalinity feed | Ground-water | Worst check | Result | Controlled by | What it means |
| AT-1 out of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AT-1 | Nov 16-30, 2026 | 2026-11-16 | 2026-11-30 | 1 | 0.9179 | 0.7434 | 1.2192 | 0.7492 | 1.0217 | 0.1967 | 0.8455 | 1.2192 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 1-15, 2026 | 2026-12-01 | 2026-12-15 | 15 | 0.9225 | 0.7635 | 1.2699 | 0.6737 | 0.9187 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 16-31, 2026 | 2026-12-16 | 2026-12-31 | 16 | 0.9906 | 0.7233 | 1.254 | 0.6677 | 0.9105 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Jan 1-15, 2027 | 2027-01-01 | 2027-01-15 | 15 | 1.1455 | 0.7133 | 1.4412 | 0.6448 | 0.8793 | 0.369 | 0.9191 | 1.4412 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Jan 16-31, 2027 | 2027-01-16 | 2027-01-31 | 16 | 1.2041 | 0.7434 | 1.5712 | 0.63 | 0.859 | 0.3215 | 0.9545 | 1.5712 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Feb 1-15, 2027 | 2027-02-01 | 2027-02-15 | 0 | 1.2869 | 0.7635 | 1.7835 | 0.6415 | 0.8747 | 0.2891 | 0.9918 | 1.7835 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Feb 16-28, 2027 | 2027-02-16 | 2027-02-28 | 0 | 1.3243 | 0.8238 | 1.9982 | 0.6376 | 0.8695 | 0.2206 | 1.0345 | 1.9982 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Mar 1-15, 2027 | 2027-03-01 | 2027-03-15 | 0 | 1.217 | 0.9243 | 2.1422 | 0.6302 | 0.8593 | 0.081 | 1.0755 | 2.1422 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Mar 16-31, 2027 | 2027-03-16 | 2027-03-31 | 0 | 1.1899 | 0.9644 | 2.1761 | 0.6316 | 0.8613 | 0.0391 | 1.1009 | 2.1761 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Apr 1-15, 2027 | 2027-04-01 | 2027-04-15 | 0 | 1.2747 | 0.9443 | 2.309 | 0.6432 | 0.8771 | 0.2669 | 1.1227 | 2.309 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Apr 16-30, 2027 | 2027-04-16 | 2027-04-30 | 0 | 1.0612 | 0.8841 | 1.7493 | 0.6348 | 0.8656 | 0.2209 | 1.1045 | 1.7493 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | May 1-15, 2027 | 2027-05-01 | 2027-05-15 | 0 | 0.8616 | 0.7736 | 1.1751 | 0.6378 | 0.8698 | 0.4847 | 1.0545 | 1.1751 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | May 16-31, 2027 | 2027-05-16 | 2027-05-31 | 0 | 0.7573 | 0.6229 | 0.8228 | 0.6572 | 0.8962 | 0.5355 | 0.9818 | 0.9818 | TIGHT | Groundwater | Can be out |
| AT-1 | Jun 1-15, 2027 | 2027-06-01 | 2027-06-15 | 0 | 0.6402 | 0.5927 | 0.6502 | 0.6576 | 0.8967 | 0.6844 | 0.9218 | 0.9218 | TIGHT | Groundwater | Can be out |
| AT-1 | Jun 16-30, 2027 | 2027-06-16 | 2027-06-30 | 0 | 0.5571 | 0.5827 | 0.5473 | 0.652 | 0.8891 | 0.5851 | 0.89 | 0.89 | PASS | Groundwater | Can be out |
| AT-1 | Jul 1-15, 2027 | 2027-07-01 | 2027-07-15 | 0 | 0.4962 | 0.5726 | 0.477 | 0.6609 | 0.9012 | 0.839 | 0.86 | 0.9012 | TIGHT | Diffusers | Can be out |
| AT-1 | Jul 16-31, 2027 | 2027-07-16 | 2027-07-31 | 0 | 0.4706 | 0.5626 | 0.4408 | 0.6589 | 0.8985 | 0.6659 | 0.83 | 0.8985 | PASS | Diffusers | Can be out |
| AT-1 | Aug 1-15, 2027 | 2027-08-01 | 2027-08-15 | 0 | 0.4279 | 0.5525 | 0.3972 | 0.6628 | 0.9038 | 0.7132 | 0.7964 | 0.9038 | TIGHT | Diffusers | Can be out |
| AT-1 | Aug 16-31, 2027 | 2027-08-16 | 2027-08-31 | 0 | 0.4902 | 0.5626 | 0.4574 | 0.725 | 0.9886 | 0.5942 | 0.7764 | 0.9886 | TIGHT | Diffusers | Can be out |
| AT-1 | Sep 1-15, 2027 | 2027-09-01 | 2027-09-15 | 0 | 0.6117 | 0.5726 | 0.5904 | 0.7914 | 1.0792 | 0.5028 | 0.7591 | 1.0792 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Sep 16-30, 2027 | 2027-09-16 | 2027-09-30 | 0 | 0.7161 | 0.5827 | 0.6991 | 0.8358 | 1.1397 | 0.3878 | 0.7527 | 1.1397 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Oct 1-15, 2027 | 2027-10-01 | 2027-10-15 | 0 | 0.859 | 0.5827 | 0.8534 | 0.8586 | 1.1708 | 0.2546 | 0.7564 | 1.1708 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Oct 16-31, 2027 | 2027-10-16 | 2027-10-31 | 0 | 0.9923 | 0.5827 | 1.0155 | 0.8743 | 1.1923 | 0.2081 | 0.7764 | 1.1923 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Nov 1-15, 2027 | 2027-11-01 | 2027-11-15 | 0 | 0.9057 | 0.7133 | 1.1488 | 0.8383 | 1.1431 | 0 | 0.8182 | 1.1488 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Nov 16-30, 2027 | 2027-11-16 | 2027-11-30 | 0 | 0.9877 | 0.7434 | 1.3118 | 0.7833 | 1.0681 | 0.1254 | 0.8455 | 1.3118 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 1-15, 2027 | 2027-12-01 | 2027-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.6737 | 0.9187 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 16-31, 2027 | 2027-12-16 | 2027-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.6677 | 0.9105 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 out of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AT-2 | Nov 16-30, 2026 | 2026-11-16 | 2026-11-30 | 0 | 0.9179 | 0.7434 | 1.2192 | 0.6655 | 1.0151 | 0.1967 | 0.8455 | 1.2192 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 1-15, 2026 | 2026-12-01 | 2026-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.5983 | 0.9127 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 16-31, 2026 | 2026-12-16 | 2026-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.593 | 0.9046 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Jan 1-15, 2027 | 2027-01-01 | 2027-01-15 | 0 | 1.1455 | 0.7133 | 1.4412 | 0.5727 | 0.8736 | 0.369 | 0.9191 | 1.4412 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Jan 16-31, 2027 | 2027-01-16 | 2027-01-31 | 0 | 1.2041 | 0.7434 | 1.5712 | 0.5595 | 0.8535 | 0.3215 | 0.9545 | 1.5712 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Feb 1-15, 2027 | 2027-02-01 | 2027-02-15 | 0 | 1.2869 | 0.7635 | 1.7835 | 0.5697 | 0.8691 | 0.2891 | 0.9918 | 1.7835 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Feb 16-28, 2027 | 2027-02-16 | 2027-02-28 | 0 | 1.3243 | 0.8238 | 1.9982 | 0.5663 | 0.8639 | 0.2206 | 1.0345 | 1.9982 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Mar 1-15, 2027 | 2027-03-01 | 2027-03-15 | 0 | 1.217 | 0.9243 | 2.1422 | 0.5597 | 0.8538 | 0.081 | 1.0755 | 2.1422 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Mar 16-31, 2027 | 2027-03-16 | 2027-03-31 | 0 | 1.1899 | 0.9644 | 2.1761 | 0.561 | 0.8558 | 0.0391 | 1.1009 | 2.1761 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Apr 1-15, 2027 | 2027-04-01 | 2027-04-15 | 0 | 1.2747 | 0.9443 | 2.309 | 0.5713 | 0.8714 | 0.2669 | 1.1227 | 2.309 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Apr 16-30, 2027 | 2027-04-16 | 2027-04-30 | 0 | 1.0612 | 0.8841 | 1.7493 | 0.5638 | 0.86 | 0.2209 | 1.1045 | 1.7493 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | May 1-15, 2027 | 2027-05-01 | 2027-05-15 | 0 | 0.8616 | 0.7736 | 1.1751 | 0.5665 | 0.8641 | 0.4847 | 1.0545 | 1.1751 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | May 16-31, 2027 | 2027-05-16 | 2027-05-31 | 15 | 0.7573 | 0.6229 | 0.8228 | 0.5838 | 0.8905 | 0.5355 | 0.9818 | 0.9818 | TIGHT | Groundwater | Can be out |
| AT-2 | Jun 1-15, 2027 | 2027-06-01 | 2027-06-15 | 15 | 0.6402 | 0.5927 | 0.6502 | 0.5841 | 0.8909 | 0.6844 | 0.9218 | 0.9218 | TIGHT | Groundwater | Can be out |
| AT-2 | Jun 16-30, 2027 | 2027-06-16 | 2027-06-30 | 15 | 0.5571 | 0.5827 | 0.5473 | 0.5791 | 0.8834 | 0.5851 | 0.89 | 0.89 | PASS | Groundwater | Can be out |
| AT-2 | Jul 1-15, 2027 | 2027-07-01 | 2027-07-15 | 15 | 0.4962 | 0.5726 | 0.477 | 0.587 | 0.8954 | 0.839 | 0.86 | 0.8954 | PASS | Diffusers | Can be out |
| AT-2 | Jul 16-31, 2027 | 2027-07-16 | 2027-07-31 | 3 | 0.4706 | 0.5626 | 0.4408 | 0.5852 | 0.8928 | 0.6659 | 0.83 | 0.8928 | PASS | Diffusers | Can be out |
| AT-2 | Aug 1-15, 2027 | 2027-08-01 | 2027-08-15 | 0 | 0.4279 | 0.5525 | 0.3972 | 0.5887 | 0.8979 | 0.7132 | 0.7964 | 0.8979 | PASS | Diffusers | Can be out |
| AT-2 | Aug 16-31, 2027 | 2027-08-16 | 2027-08-31 | 0 | 0.4902 | 0.5626 | 0.4574 | 0.6439 | 0.9822 | 0.5942 | 0.7764 | 0.9822 | TIGHT | Diffusers | Can be out |
| AT-2 | Sep 1-15, 2027 | 2027-09-01 | 2027-09-15 | 0 | 0.6117 | 0.5726 | 0.5904 | 0.7029 | 1.0723 | 0.5028 | 0.7591 | 1.0723 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-2 | Sep 16-30, 2027 | 2027-09-16 | 2027-09-30 | 0 | 0.7161 | 0.5827 | 0.6991 | 0.7423 | 1.1324 | 0.3878 | 0.7527 | 1.1324 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-2 | Oct 1-15, 2027 | 2027-10-01 | 2027-10-15 | 0 | 0.859 | 0.5827 | 0.8534 | 0.7626 | 1.1632 | 0.2546 | 0.7564 | 1.1632 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-2 | Oct 16-31, 2027 | 2027-10-16 | 2027-10-31 | 0 | 0.9923 | 0.5827 | 1.0155 | 0.7766 | 1.1846 | 0.2081 | 0.7764 | 1.1846 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-2 | Nov 1-15, 2027 | 2027-11-01 | 2027-11-15 | 0 | 0.9057 | 0.7133 | 1.1488 | 0.7445 | 1.1357 | 0 | 0.8182 | 1.1488 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Nov 16-30, 2027 | 2027-11-16 | 2027-11-30 | 0 | 0.9877 | 0.7434 | 1.3118 | 0.6957 | 1.0612 | 0.1254 | 0.8455 | 1.3118 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 1-15, 2027 | 2027-12-01 | 2027-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.5983 | 0.9127 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 16-31, 2027 | 2027-12-16 | 2027-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.593 | 0.9046 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-3 out of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (55 more rows and more columns in the original file)

**Sheet: Checks B-K**

| Checks by half-month: Brayton-Kell rev 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block takes one unit out for every half-month, whether or not the sequence does. Percent of limit: 90% or less passes, 90 to 100% tight, over 100% fails. Workings are to the right of column Q. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit out | Half-month | From | To | Days out in the sequence | Nitrification: MLSS needed | Clarifier overflow | Clarifier solids | Blowers | Diffusers | Alkalinity feed | Ground-water | Worst check | Result | Controlled by | What it means |
| AT-1 out of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AT-1 | Nov 16-30, 2026 | 2026-11-16 | 2026-11-30 | 0 | 0.9179 | 0.7434 | 1.2192 | 0.6319 | 1.0217 | 0.1967 | 0.8455 | 1.2192 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 1-15, 2026 | 2026-12-01 | 2026-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.5682 | 0.9187 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 16-31, 2026 | 2026-12-16 | 2026-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.5632 | 0.9105 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Jan 1-15, 2027 | 2027-01-01 | 2027-01-15 | 0 | 1.1455 | 0.7133 | 1.4412 | 0.5439 | 0.8793 | 0.369 | 0.9191 | 1.4412 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Jan 16-31, 2027 | 2027-01-16 | 2027-01-31 | 0 | 1.2041 | 0.7434 | 1.5712 | 0.5313 | 0.859 | 0.3215 | 0.9545 | 1.5712 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Feb 1-15, 2027 | 2027-02-01 | 2027-02-15 | 0 | 1.2869 | 0.7635 | 1.7835 | 0.541 | 0.8747 | 0.2891 | 0.9918 | 1.7835 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Feb 16-28, 2027 | 2027-02-16 | 2027-02-28 | 0 | 1.3243 | 0.8238 | 1.9982 | 0.5378 | 0.8695 | 0.2206 | 1.0345 | 1.9982 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Mar 1-15, 2027 | 2027-03-01 | 2027-03-15 | 0 | 1.217 | 0.9243 | 2.1422 | 0.5315 | 0.8593 | 0.081 | 1.0755 | 2.1422 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Mar 16-31, 2027 | 2027-03-16 | 2027-03-31 | 0 | 1.1899 | 0.9644 | 2.1761 | 0.5327 | 0.8613 | 0.0391 | 1.1009 | 2.1761 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Apr 1-15, 2027 | 2027-04-01 | 2027-04-15 | 0 | 1.2747 | 0.9443 | 2.309 | 0.5425 | 0.8771 | 0.2669 | 1.1227 | 2.309 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | Apr 16-30, 2027 | 2027-04-16 | 2027-04-30 | 0 | 1.0612 | 0.8841 | 1.7493 | 0.5354 | 0.8656 | 0.2209 | 1.1045 | 1.7493 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | May 1-15, 2027 | 2027-05-01 | 2027-05-15 | 13 | 0.8616 | 0.7736 | 1.1751 | 0.538 | 0.8698 | 0.4847 | 1.0545 | 1.1751 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-1 | May 16-31, 2027 | 2027-05-16 | 2027-05-31 | 16 | 0.7573 | 0.6229 | 0.8228 | 0.5544 | 0.8962 | 0.5355 | 0.9818 | 0.9818 | TIGHT | Groundwater | Can be out |
| AT-1 | Jun 1-15, 2027 | 2027-06-01 | 2027-06-15 | 15 | 0.6402 | 0.5927 | 0.6502 | 0.5546 | 0.8967 | 0.6844 | 0.9218 | 0.9218 | TIGHT | Groundwater | Can be out |
| AT-1 | Jun 16-30, 2027 | 2027-06-16 | 2027-06-30 | 15 | 0.5571 | 0.5827 | 0.5473 | 0.55 | 0.8891 | 0.5851 | 0.89 | 0.89 | PASS | Groundwater | Can be out |
| AT-1 | Jul 1-15, 2027 | 2027-07-01 | 2027-07-15 | 4 | 0.4962 | 0.5726 | 0.477 | 0.5574 | 0.9012 | 0.839 | 0.86 | 0.9012 | TIGHT | Diffusers | Can be out |
| AT-1 | Jul 16-31, 2027 | 2027-07-16 | 2027-07-31 | 0 | 0.4706 | 0.5626 | 0.4408 | 0.5558 | 0.8985 | 0.6659 | 0.83 | 0.8985 | PASS | Diffusers | Can be out |
| AT-1 | Aug 1-15, 2027 | 2027-08-01 | 2027-08-15 | 0 | 0.4279 | 0.5525 | 0.3972 | 0.559 | 0.9038 | 0.7132 | 0.7964 | 0.9038 | TIGHT | Diffusers | Can be out |
| AT-1 | Aug 16-31, 2027 | 2027-08-16 | 2027-08-31 | 0 | 0.4902 | 0.5626 | 0.4574 | 0.6115 | 0.9886 | 0.5942 | 0.7764 | 0.9886 | TIGHT | Diffusers | Can be out |
| AT-1 | Sep 1-15, 2027 | 2027-09-01 | 2027-09-15 | 0 | 0.6117 | 0.5726 | 0.5904 | 0.6675 | 1.0792 | 0.5028 | 0.7591 | 1.0792 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Sep 16-30, 2027 | 2027-09-16 | 2027-09-30 | 0 | 0.7161 | 0.5827 | 0.6991 | 0.7049 | 1.1397 | 0.3878 | 0.7527 | 1.1397 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Oct 1-15, 2027 | 2027-10-01 | 2027-10-15 | 0 | 0.859 | 0.5827 | 0.8534 | 0.7242 | 1.1708 | 0.2546 | 0.7564 | 1.1708 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Oct 16-31, 2027 | 2027-10-16 | 2027-10-31 | 0 | 0.9923 | 0.5827 | 1.0155 | 0.7374 | 1.1923 | 0.2081 | 0.7764 | 1.1923 | FAIL | Diffusers | Not allowed: ammonia limit at risk |
| AT-1 | Nov 1-15, 2027 | 2027-11-01 | 2027-11-15 | 0 | 0.9057 | 0.7133 | 1.1488 | 0.707 | 1.1431 | 0 | 0.8182 | 1.1488 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Nov 16-30, 2027 | 2027-11-16 | 2027-11-30 | 0 | 0.9877 | 0.7434 | 1.3118 | 0.6606 | 1.0681 | 0.1254 | 0.8455 | 1.3118 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 1-15, 2027 | 2027-12-01 | 2027-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.5682 | 0.9187 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-1 | Dec 16-31, 2027 | 2027-12-16 | 2027-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.5632 | 0.9105 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 out of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AT-2 | Nov 16-30, 2026 | 2026-11-16 | 2026-11-30 | 0 | 0.9179 | 0.7434 | 1.2192 | 0.5482 | 0.4583 | 0.1967 | 0.8455 | 1.2192 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 1-15, 2026 | 2026-12-01 | 2026-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.4929 | 0.412 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 16-31, 2026 | 2026-12-16 | 2026-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.4885 | 0.4084 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Jan 1-15, 2027 | 2027-01-01 | 2027-01-15 | 0 | 1.1455 | 0.7133 | 1.4412 | 0.4718 | 0.3944 | 0.369 | 0.9191 | 1.4412 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Jan 16-31, 2027 | 2027-01-16 | 2027-01-31 | 0 | 1.2041 | 0.7434 | 1.5712 | 0.4609 | 0.3853 | 0.3215 | 0.9545 | 1.5712 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Feb 1-15, 2027 | 2027-02-01 | 2027-02-15 | 0 | 1.2869 | 0.7635 | 1.7835 | 0.4693 | 0.3923 | 0.2891 | 0.9918 | 1.7835 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Feb 16-28, 2027 | 2027-02-16 | 2027-02-28 | 0 | 1.3243 | 0.8238 | 1.9982 | 0.4665 | 0.39 | 0.2206 | 1.0345 | 1.9982 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Mar 1-15, 2027 | 2027-03-01 | 2027-03-15 | 0 | 1.217 | 0.9243 | 2.1422 | 0.461 | 0.3854 | 0.081 | 1.0755 | 2.1422 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Mar 16-31, 2027 | 2027-03-16 | 2027-03-31 | 0 | 1.1899 | 0.9644 | 2.1761 | 0.4621 | 0.3863 | 0.0391 | 1.1009 | 2.1761 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Apr 1-15, 2027 | 2027-04-01 | 2027-04-15 | 0 | 1.2747 | 0.9443 | 2.309 | 0.4706 | 0.3934 | 0.2669 | 1.1227 | 2.309 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | Apr 16-30, 2027 | 2027-04-16 | 2027-04-30 | 0 | 1.0612 | 0.8841 | 1.7493 | 0.4644 | 0.3882 | 0.2209 | 1.1045 | 1.7493 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | May 1-15, 2027 | 2027-05-01 | 2027-05-15 | 0 | 0.8616 | 0.7736 | 1.1751 | 0.4666 | 0.3901 | 0.4847 | 1.0545 | 1.1751 | FAIL | Clarifier solids | Not allowed: empty tank can lift |
| AT-2 | May 16-31, 2027 | 2027-05-16 | 2027-05-31 | 0 | 0.7573 | 0.6229 | 0.8228 | 0.4809 | 0.402 | 0.5355 | 0.9818 | 0.9818 | TIGHT | Groundwater | Can be out |
| AT-2 | Jun 1-15, 2027 | 2027-06-01 | 2027-06-15 | 0 | 0.6402 | 0.5927 | 0.6502 | 0.4811 | 0.4022 | 0.6844 | 0.9218 | 0.9218 | TIGHT | Groundwater | Can be out |
| AT-2 | Jun 16-30, 2027 | 2027-06-16 | 2027-06-30 | 0 | 0.5571 | 0.5827 | 0.5473 | 0.477 | 0.3988 | 0.5851 | 0.89 | 0.89 | PASS | Groundwater | Can be out |
| AT-2 | Jul 1-15, 2027 | 2027-07-01 | 2027-07-15 | 11 | 0.4962 | 0.5726 | 0.477 | 0.4835 | 0.4042 | 0.839 | 0.86 | 0.86 | PASS | Groundwater | Can be out |
| AT-2 | Jul 16-31, 2027 | 2027-07-16 | 2027-07-31 | 16 | 0.4706 | 0.5626 | 0.4408 | 0.4821 | 0.403 | 0.6659 | 0.83 | 0.83 | PASS | Groundwater | Can be out |
| AT-2 | Aug 1-15, 2027 | 2027-08-01 | 2027-08-15 | 15 | 0.4279 | 0.8288 | 0.5214 | 0.4849 | 0.4054 | 0.7132 | 0.7964 | 0.8288 | PASS | Clarifier overflow | Not allowed: two units down |
| AT-2 | Aug 16-31, 2027 | 2027-08-16 | 2027-08-31 | 16 | 0.4902 | 0.8439 | 0.6014 | 0.5304 | 0.4434 | 0.5942 | 0.7764 | 0.8439 | PASS | Clarifier overflow | Not allowed: two units down |
| AT-2 | Sep 1-15, 2027 | 2027-09-01 | 2027-09-15 | 5 | 0.6117 | 0.859 | 0.7774 | 0.579 | 0.4841 | 0.5028 | 0.7591 | 0.859 | PASS | Clarifier overflow | Not allowed: two units down |
| AT-2 | Sep 16-30, 2027 | 2027-09-16 | 2027-09-30 | 0 | 0.7161 | 0.5827 | 0.6991 | 0.6115 | 0.5112 | 0.3878 | 0.7527 | 0.7527 | PASS | Groundwater | Can be out |
| AT-2 | Oct 1-15, 2027 | 2027-10-01 | 2027-10-15 | 0 | 0.859 | 0.5827 | 0.8534 | 0.6282 | 0.5251 | 0.2546 | 0.7564 | 0.859 | PASS | MLSS ceiling | Can be out |
| AT-2 | Oct 16-31, 2027 | 2027-10-16 | 2027-10-31 | 0 | 0.9923 | 0.5827 | 1.0155 | 0.6397 | 0.5348 | 0.2081 | 0.7764 | 1.0155 | FAIL | Clarifier solids | Not allowed: ammonia limit at risk |
| AT-2 | Nov 1-15, 2027 | 2027-11-01 | 2027-11-15 | 0 | 0.9057 | 0.7133 | 1.1488 | 0.6133 | 0.5127 | 0 | 0.8182 | 1.1488 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Nov 16-30, 2027 | 2027-11-16 | 2027-11-30 | 0 | 0.9877 | 0.7434 | 1.3118 | 0.5731 | 0.4791 | 0.1254 | 0.8455 | 1.3118 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 1-15, 2027 | 2027-12-01 | 2027-12-15 | 0 | 0.9225 | 0.7635 | 1.2699 | 0.4929 | 0.412 | 0.2349 | 0.88 | 1.2699 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-2 | Dec 16-31, 2027 | 2027-12-16 | 2027-12-31 | 0 | 0.9906 | 0.7233 | 1.254 | 0.4885 | 0.4084 | 0.4237 | 0.9091 | 1.254 | FAIL | Clarifier solids | Gives up winter nitrogen treatment |
| AT-3 out of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (55 more rows and more columns in the original file)

**Sheet: Winter cost**

| What the winter outage gives up and what it costs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Follows the working sequence. Counts every tank-outage day in a November-to-April half-month that fails a process check, plus recovery. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | If nitrification is like Feb-Mar 2025 | Budget: nitrification lost completely |   |   |   |   |   |   |   |   |   |   |   |
| Share of nitrification lost | 0.3821 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Winter premium | 70000 | 70000 |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen credits | 25979.5 | 67994.2 |   |   |   |   |   |   |   |   |   |   |   |
| Total | 95979.5 | 137994 |   |   |   |   |   |   |   |   |   |   |   |
| credits bought for calendar 2026 | 9866.9 | 25823.9 |   |   |   |   |   |   |   |   |   |   |   |
| credits bought for calendar 2027 | 16112.6 | 42170.3 |   |   |   |   |   |   |   |   |   |   |   |
| Days allowed for nitrification to come back after the tank returns | 21 | It took 13 days in March 2025 (March 13 to 26) |   |   |   |   |   |   |   |   |   |   |   |
| Tanks open in December, January or February | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| MLSS to hold in the winter outage, mg/L | 2100 | Set so that two clarifiers can carry the record peak hour if C-1 trips |   |   |   |   |   |   |   |   |   |   |   |
| Every pound of nitrogen that is not nitrified skips the nitrate removal in the selectors, so 30% of it leaves as extra total nitrogen. The plant is over its 265 lb/d limit every year, so each extra pound is bought. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Half-month | AT-1 days, failed | AT-2 days, failed | AT-3 days, failed | Recovery days | Days without reliable nitrification | N normally oxidized, lb/d | Extra total N if all lost, lb/d | Equalized lb in the period | Credits, budget case | Two clarifiers can hold, MLSS mg/L | Aerobic SRT at the MLSS above, d | Calculated ammonia-N at that SRT, mg/L | Ammonia-N if nitrification is lost, mg/L |
| Nov 16-30, 2026 | 1 | 0 | 0 | 0 | 1 | 523.515 | 157.055 | 100.515 | 753.862 | 2237.86 | 5.3003 | 1.3232 | 19.3973 |
| Dec 1-15, 2026 | 15 | 0 | 0 | 0 | 15 | 539.867 | 161.96 | 1554.82 | 11661.1 | 2154.52 | 6.2238 | 1.314 | 19.7957 |
| Dec 16-31, 2026 | 16 | 0 | 0 | 0 | 16 | 581.985 | 174.595 | 1787.86 | 13408.9 | 2353.19 | 6.5101 | 1.4981 | 21.0236 |
| Jan 1-15, 2027 | 15 | 0 | 0 | 0 | 15 | 561.498 | 168.45 | 1617.11 | 12128.4 | 2370.28 | 6.6685 | 2.0445 | 20.5829 |
| Jan 16-31, 2027 | 16 | 0 | 0 | 0 | 16 | 556.701 | 167.01 | 1710.18 | 12826.4 | 2277.64 | 6.8324 | 2.2925 | 20.0105 |
| Feb 1-15, 2027 | 0 | 0 | 0 | 15 | 15 | 569.825 | 170.948 | 1641.1 | 12308.2 |   |   |   |   |
| Feb 16-28, 2027 | 0 | 0 | 0 | 6 | 6 | 567.981 | 170.394 | 654.314 | 4907.35 |   |   |   |   |
| Mar 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 559.254 | 167.776 | 0 | 0 |   |   |   |   |
| Mar 16-31, 2027 | 0 | 0 | 0 | 0 | 0 | 543.165 | 162.949 | 0 | 0 |   |   |   |   |
| Apr 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 509.605 | 152.881 | 0 | 0 |   |   |   |   |
| Apr 16-30, 2027 | 0 | 0 | 0 | 0 | 0 | 511.912 | 153.574 | 0 | 0 |   |   |   |   |
| May 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 532.762 | 159.829 | 0 | 0 |   |   |   |   |
| May 16-31, 2027 | 0 | 0 | 0 | 0 | 0 | 549.904 | 164.971 | 0 | 0 |   |   |   |   |
| Jun 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 562.041 | 168.612 | 0 | 0 |   |   |   |   |
| Jun 16-30, 2027 | 0 | 0 | 0 | 0 | 0 | 535.418 | 160.625 | 0 | 0 |   |   |   |   |
| Jul 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 563.113 | 168.934 | 0 | 0 |   |   |   |   |
| Jul 16-31, 2027 | 0 | 0 | 0 | 0 | 0 | 545.517 | 163.655 | 0 | 0 |   |   |   |   |
| Aug 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 540.735 | 162.22 | 0 | 0 |   |   |   |   |
| Aug 16-31, 2027 | 0 | 0 | 0 | 0 | 0 | 516.05 | 154.815 | 0 | 0 |   |   |   |   |
| Sep 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 492.751 | 147.825 | 0 | 0 |   |   |   |   |
| Sep 16-30, 2027 | 0 | 0 | 0 | 0 | 0 | 470.781 | 141.234 | 0 | 0 |   |   |   |   |
| Oct 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 445.535 | 133.661 | 0 | 0 |   |   |   |   |
| Oct 16-31, 2027 | 0 | 0 | 0 | 0 | 0 | 437.783 | 131.335 | 0 | 0 |   |   |   |   |
| Nov 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 482.681 | 144.804 | 0 | 0 |   |   |   |   |
| Nov 16-30, 2027 | 0 | 0 | 0 | 0 | 0 | 509.048 | 152.714 | 0 | 0 |   |   |   |   |
| Dec 1-15, 2027 | 0 | 0 | 0 | 0 | 0 | 539.867 | 161.96 | 0 | 0 |   |   |   |   |
| Dec 16-31, 2027 | 0 | 0 | 0 | 0 | 0 | 581.985 | 174.595 | 0 | 0 |   |   |   |   |
| Ammonia and the January toxicity test |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The permit test fails if half-strength effluent kills half the test animals. These are published LC50 values for the more sensitive of the two species (Daphnia pulex, 25.8 mg/L total ammonia-N at pH 8; fathead minnow is 43.6), scaled for pH with the EPA 1999 acute formula. They are not from the … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| pH in the test beaker | LC50, ammonia-N mg/L | Effluent ammonia-N that would fail, mg/L | If ammonia is 9 mg/L (2025 high) | If nitrification is lost |   |   |   |   |   |   |   |   |   |
| 7 | 110.671 | 221.343 | passes | passes |   |   |   |   |   |   |   |   |   |
| 7.5 | 60.9894 | 121.979 | passes | passes |   |   |   |   |   |   |   |   |   |
| 8 | 25.78 | 51.56 | passes | passes |   |   |   |   |   |   |   |   |   |
| 8.3 | 14.4568 | 28.9137 | passes | passes |   |   |   |   |   |   |   |   |   |
| 8.5 | 9.8211 | 19.6422 | passes | fails |   |   |   |   |   |   |   |   |   |
| 8.7 | 6.7594 | 13.5188 | passes | fails |   |   |   |   |   |   |   |   |   |

**Sheet: Field check**

| What happened in June 2025 and February-March 2025 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Curtis Rodriguez raised both events. The question is what caused the ammonia each time. |   |   |   |   |   |   |   |   |   |   |   |
| AT-2 out of service, May 27 to June 28, 2025 |   |   |   |   |   |   |   |   |   |   |   |
| Stretch | From | To | AT-2 down? | Mg(OH)2 feed, gal/d | Effluent ammonia-N, average | Highest | Effluent alkalinity | MLSS in AT-1, mg/L |   |   |   |
| Before the outage | 2025-05-13 | 2025-05-26 | No | 84.7143 | 0.63 | 0.79 | 64.8333 | 2769 |   |   |   |
| Tank down, feed running | 2025-05-27 | 2025-06-02 | Yes | 83.2857 | 0.5167 | 0.62 | 68.6667 | 3826 |   |   |   |
| Tank down, feed failed | 2025-06-03 | 2025-06-19 | Yes | 0 | 3.4062 | 5.96 | 29.625 | 3428.46 |   |   |   |
| Tank down, feed restored | 2025-06-21 | 2025-06-27 | Yes | 84.5714 | 0.5233 | 0.61 | 62.3333 | 3276 |   |   |   |
| All of June 2025 | 2025-06-01 | 2025-06-30 |   | 37.0667 | 2.2877 | 5.96 | 42.8462 | 3349.05 |   |   |   |
| Two tanks nitrified for a week before the feed failed and for a week after it came back, with AT-2 down the whole time. The feed pump failure caused the June violation, not the missing tank. |   |   |   |   |   |   |   |   |   |   |   |
| MLSS that ES-07 asks for with AT-2 out in June, mg/L (June 1-15, June 16-30): |   |   |   | 2560.79 | 2228.53 |   |   |   |   |   |   |
| C-1 out of service, February 14 to March 12, 2025 |   |   |   |   |   |   |   |   |   |   |   |
| Stretch | From | To | Clarifiers | MLSS in AT-1, mg/L | Effluent ammonia-N, average | Highest | Highest peak hour, MGD | Effluent TSS, highest |   |   |   |
| Before the storm | 2025-02-01 | 2025-02-12 | 3 | 3211.25 | 1.028 | 1.14 | 6.5 | 11 |   |   |   |
| C-1 out, low MLSS held | 2025-02-20 | 2025-03-12 | 2 | 1251.33 | 8.23 | 9.18 | 7.6 | 18 |   |   |   |
| Rebuilding MLSS | 2025-03-13 | 2025-03-25 | 3 | 2203.33 | 4.3117 | 8.04 | 6.3 | 11 |   |   |   |
| Recovered | 2025-03-26 | 2025-04-10 | 3 | 3124.17 | 0.7886 | 1.05 | 7 | 12 |   |   |   |
| Two clarifiers in winter are over the 1,000 gpd/sf overflow limit at peak flow, so Curtis is right about C-1. At about 1,250 mg/L they did hold a 7.6 MGD peak hour without losing solids. |   |   |   |   |   |   |   |   |   |   |   |
| Total nitrogen: February 16 to March 18, low-MLSS year against the years either side |   |   |   |   |   |   |   |   |   |   |   |
| Year | From | To | Total N, lb/d | Ammonia-N, mg/L | Flow, MGD |   |   |   |   |   |   |
| 2024 | 2024-02-16 | 2024-03-18 | 474.709 | 1.1054 | 4.18 |   |   |   |   |   |   |
| 2025 | 2025-02-16 | 2025-03-18 | 544.603 | 7.4714 | 4.0439 |   |   |   |   |   |   |
| 2026 | 2026-02-16 | 2026-03-18 | 481.788 | 1.0669 | 3.8223 |   |   |   |   |   |   |
| Extra total N in 2025, measured, lb/d |   | 66.3549 |   |   |   |   |   |   |   |   |   |
| Extra total N by the 30% rule used for the cost, lb/d |   | 64.6047 |   |   |   |   |   |   |   |   |   |
| Share of nitrification lost in that stretch |   | 0.3821 |   |   |   |   |   |   |   |   |   |
| Do the ES-07 formulas match this plant? Average conditions, all three tanks, ceramic discs |   |   |   |   |   |   |   |   |   |   |   |
| Half-month | Key | Average flow, MGD | Average BOD, lb/d | Average TKN, lb/d | PE alkalinity | Mg(OH)2, gal/d | Alum, gal/d | Effluent alk, calculated | Effluent alk, measured | Air, calculated scfm | Air, measured scfm |
| Jan 1-15 | 11 | 3.3724 | 3469.23 | 774.9 | 145.5 | 84.3556 | 0 | 65.8417 | 69.7778 | 2547.06 | 2640.22 |
| Jan 16-31 | 12 | 3.4202 | 3409.29 | 770.606 | 143.75 | 83.9792 | 0 | 65.6041 | 71.25 | 2502.51 | 2615 |
| Feb 1-15 | 21 | 3.5544 | 3386.61 | 783.284 | 141.6 | 83.7556 | 0 | 64.0819 | 68.95 | 2503.57 | 2604 |
| Feb 16-28 | 22 | 3.8293 | 3334.19 | 789.387 | 137.823 | 83.775 | 0 | 65.3767 | 81.5882 | 2482.01 | 2475.75 |
| Mar 1-15 | 31 | 4.1109 | 3390.05 | 783.084 | 134.21 | 83.7111 | 0 | 69.2831 | 87.2632 | 2488.94 | 2438.44 |
| Mar 16-31 | 32 | 4.2175 | 3405.51 | 774.323 | 131.762 | 83.625 | 0 | 70.453 | 77.381 | 2484.71 | 2562.71 |
| Apr 1-15 | 41 | 4.2769 | 3473.2 | 776.018 | 128.722 | 83.4889 | 136.844 | 62.344 | 65.1111 | 2490.95 | 2581.56 |
| Apr 16-30 | 42 | 4.1142 | 3420.12 | 769.423 | 133.2 | 83.5333 | 149.111 | 63.3358 | 65 | 2483.41 | 2628.89 |
| May 1-15 | 51 | 3.6716 | 3380.16 | 773.003 | 139.889 | 83.3778 | 150.8 | 58.4473 | 61.1667 | 2502.31 | 2640.22 |
| May 16-31 | 52 | 3.5373 | 3438.42 | 779.869 | 142.842 | 84.3333 | 151.208 | 57.3172 | 60.1053 | 2556.15 | 2690.42 |
| Jun 1-15 | 61 | 3.3078 | 3403.88 | 787.247 | 146.8 | 59.4667 | 149.822 | 40.3563 | 46.05 | 2575.12 | 2686.22 |
| Jun 16-30 | 62 | 3.2091 | 3381.37 | 760.992 | 149.158 | 77.0889 | 149.111 | 53.5581 | 54.2105 | 2534.33 | 2703.11 |
| Jul 1-15 | 71 | 2.9769 | 3432.84 | 788.971 | 152.632 | 83.6 | 152.244 | 45.3479 | 48.9474 | 2615.3 | 2727.78 |
| Jul 16-31 | 72 | 2.9517 | 3432.2 | 770.053 | 155.286 | 83.5208 | 148.104 | 52.0275 | 52.8571 | 2588.3 | 2743.75 |
| Aug 1-15 | 81 | 2.8491 | 3459.96 | 772.655 | 157.737 | 83.6444 | 149.578 | 49.8067 | 48.8421 | 2609.79 | 2749.33 |
| Aug 16-31 | 82 | 2.831 | 3858.8 | 778.18 | 158.158 | 84.3333 | 150.646 | 53.4273 | 54.3158 | 2779.41 | 2961.04 |
| Sep 1-15 | 91 | 2.8284 | 4324.46 | 785.476 | 156.556 | 83.1556 | 148.6 | 55.4109 | 55.5556 | 2975.89 | 3079.33 |
| Sep 16-30 | 92 | 2.8438 | 4715.36 | 769.98 | 157.895 | 84.8444 | 150.667 | 67.0714 | 66.1053 | 3100.09 | 3147.56 |
| Oct 1-15 | 101 | 2.9122 | 4842.49 | 773.883 | 155.105 | 84.5556 | 150 | 67.3056 | 67.2105 | 3148.81 | 3235.33 |
| Oct 16-31 | 102 | 3.0194 | 5042.63 | 773.584 | 152.762 | 84.1667 | 150.438 | 70.8522 | 71.4762 | 3215.11 | 3268.96 |
| Nov 1-15 | 111 | 3.1578 | 4723.08 | 769.736 | 150.833 | 83.4667 | 0 | 77.9079 | 78.8889 | 3119.8 | 3180 |
| Nov 16-30 | 112 | 3.2709 | 4300.9 | 779.14 | 146.947 | 84.4889 | 0 | 71.4337 | 74.4211 | 2942.28 | 3030.44 |
| Dec 1-15 | 121 | 3.3344 | 3698.88 | 767.697 | 146.412 | 84.4 | 0 | 69.4243 | 71.1765 | 2660.7 | 2834.89 |
| Dec 16-31 | 122 | 3.3448 | 3472.12 | 783.216 | 146.429 | 84.0625 | 0 | 64.0635 | 67.4762 | 2580.25 | 2691.88 |
| Average |   |   |   |   |   |   |   | 61.6699 | 65.2136 | 2686.95 | 2788.2 |
| The June row includes 17 days without Mg(OH)2 in 2025. The Feb and Mar rows include the weeks of low nitrification in 2025, which leaves more alkalinity than calculated. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Conditions**

| Planning conditions by half-month (ES-07 section 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to L feed the checks. The year-by-year averages they come from are to the right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Flow, MGD |
| Half-month | Key | Flow, highest average, MGD | Peak hour, record, MGD | BOD load, lb/d | TKN load, lb/d | Coldest 7-day, °C | Warmest average, °C | SVI, 90th pct | PE alkalinity, lowest average | Alum, gal/d | Groundwater high, NGVD 29 | Peak hour on an ordinary day (mean), MGD | Ridgeline 2025, lb/d | Press line growth applies? | 2023 |
| Jan 1-15 | 11 | 3.438 | 7.1 | 3513.46 | 784.46 | 9.3143 | 9.9067 | 145.6 | 143 | 0 | 147.11 | 4.9267 | 0 | 0 |   |
| Jan 16-31 | 12 | 3.5112 | 7.4 | 3429.14 | 777.56 | 8.7 | 9.025 | 147 | 141.857 | 0 | 147.5 | 5.0292 | 0 | 0 |   |
| Feb 1-15 | 21 | 3.7073 | 7.6 | 3495.15 | 797.615 | 8.3143 | 8.5733 | 154 | 140.333 | 0 | 147.91 | 5.2244 | 0 | 0 |   |
| Feb 16-28 | 22 | 3.98 | 8.2 | 3470.69 | 800.402 | 8.0286 | 8.5143 | 159.1 | 135.667 | 0 | 148.38 | 5.605 | 0 | 0 |   |
| Mar 1-15 | 31 | 4.2247 | 9.2 | 3429.82 | 795.018 | 8.6143 | 8.76 | 170 | 133.5 | 0 | 148.83 | 5.9956 | 0 | 0 |   |
| Mar 16-31 | 32 | 4.3975 | 9.6 | 3478.22 | 784.615 | 8.9143 | 9.475 | 171 | 128.571 | 0 | 149.11 | 6.0292 | 0 | 0 |   |
| Apr 1-15 | 41 | 4.4693 | 9.4 | 3647.12 | 785.588 | 10.0143 | 11.2333 | 171.9 | 124.167 | 136.844 | 149.35 | 6.2511 | 0 | 0 | 4.1573 |
| Apr 16-30 | 42 | 4.2867 | 8.8 | 3531.34 | 778.283 | 11.3429 | 12.76 | 165 | 130.667 | 149.111 | 149.15 | 6.0222 | 0 | 0 | 4.0307 |
| May 1-15 | 51 | 3.71 | 7.7 | 3458.65 | 783.466 | 13.0714 | 13.9333 | 149.8 | 138.5 | 150.8 | 148.6 | 5.2733 | 0 | 0 | 3.6067 |
| May 16-31 | 52 | 3.6688 | 6.2 | 3526.61 | 803.154 | 14.5 | 15.7688 | 135.6 | 141 | 151.208 | 147.8 | 5.0479 | 0 | 0 | 3.3937 |
| Jun 1-15 | 61 | 3.404 | 5.9 | 3461.27 | 806.496 | 15.9857 | 17.44 | 129 | 144.857 | 149.822 | 147.14 | 4.7378 | 0 | 0 | 3.2707 |
| Jun 16-30 | 62 | 3.242 | 5.8 | 3490.72 | 777.972 | 17.5 | 18.9733 | 124.6 | 148.571 | 149.111 | 146.79 | 4.6044 | 0 | 0 | 3.1873 |
| Jul 1-15 | 71 | 2.9927 | 5.7 | 3455.81 | 798.718 | 18.6143 | 19.9667 | 121.9 | 152.167 | 152.244 | 146.46 | 4.3244 | 0 | 0 | 2.9467 |
| Jul 16-31 | 72 | 3.0369 | 5.6 | 3494.7 | 783.993 | 19.3 | 20.7812 | 118 | 154.286 | 148.104 | 146.13 | 4.2708 | 0 | 0 | 2.8675 |
| Aug 1-15 | 81 | 2.924 | 5.5 | 3539.87 | 779.121 | 20.4714 | 21.1933 | 118.6 | 155.286 | 149.578 | 145.76 | 4.0689 | 0 | 0 | 2.7367 |
| Aug 16-31 | 82 | 2.8737 | 5.6 | 3968.92 | 783.489 | 20.7 | 21.0125 | 117 | 157.286 | 150.646 | 145.54 | 4.1021 | 490 | 1 | 2.7812 |
| Sep 1-15 | 91 | 2.9307 | 5.7 | 4413.8 | 792.972 | 19.8286 | 20.88 | 122.9 | 153.6 | 148.6 | 145.35 | 4.1044 | 1020 | 1 | 2.9307 |
| Sep 16-30 | 92 | 2.9053 | 5.8 | 4782.56 | 793.342 | 19.1143 | 19.68 | 123 | 155.167 | 150.667 | 145.28 | 4.1289 | 1270 | 1 | 2.814 |
| Oct 1-15 | 101 | 3.006 | 5.8 | 4994.53 | 784.679 | 17.7571 | 18.82 | 126.9 | 151.667 | 150 | 145.32 | 4.2133 | 1490 | 1 | 2.7853 |
| Oct 16-31 | 102 | 3.06 | 5.8 | 5144.54 | 786.799 | 16.5857 | 17.7563 | 132.5 | 150.143 | 150.438 | 145.54 | 4.3875 | 1560 | 1 | 3.06 |
| Nov 1-15 | 111 | 3.2493 | 7.1 | 4801.63 | 777.369 | 15.2 | 15.7933 | 147 | 149 | 0 | 146 | 4.5867 | 1340 | 1 | 3.14 |
| Nov 16-30 | 112 | 3.412 | 7.4 | 4420.42 | 784.987 | 13.3571 | 14.1133 | 150 | 143.143 | 0 | 146.3 | 4.7489 | 960 | 1 | 3.412 |
| Dec 1-15 | 121 | 3.444 | 7.6 | 3764.48 | 773.763 | 11.8143 | 12.5733 | 152.9 | 144 | 0 | 146.68 | 4.8644 | 350 | 0 | 3.444 |
| Dec 16-31 | 122 | 3.485 | 7.2 | 3598.92 | 809.607 | 10.7714 | 11.2312 | 145 | 143.571 | 0 | 147 | 4.9104 | 0 | 0 | 3.3475 |
| Flow, loads and temperature for air are the highest half-month average among the three years on record. Loads use sample days only. The coldest 7-day average uses 7-day runs that fall inside the half-month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The record peak on March 18, 2024 is 9.6 MGD. Groundwater is the highest MW-2 reading; readings are two weeks apart, so the true high can be a little higher. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells are inputs. Everything else in the workbook follows from these, the start dates on "Sequence", and the plant record. |   |   |   |   |   |   |
| Nitrification (ES-07 section 3) |   |   |   |   |   |   |
| Maximum growth rate at 20 °C | 0.9 | per day |   |   |   | ES-07 |
| temperature factor | 1.072 |   |   |   |   | ES-07 |
| Decay rate at 20 °C | 0.17 | per day |   |   |   | ES-07 |
| temperature factor | 1.029 |   |   |   |   | ES-07 |
| Half-saturation, ammonia-N | 0.5 | mg/L |   |   |   | ES-07 |
| Half-saturation, DO | 0.5 | mg/L |   |   |   | ES-07 |
| Planning effluent ammonia-N | 1 | mg/L |   |   |   | ES-07 |
| Operating DO | 2 | mg/L |   |   |   | ES-07 |
| Safety factor on minimum SRT | 1.5 |   |   |   |   | ES-07 |
| MLSS ceiling, any site | 4000 | mg/L |   |   |   | ES-07 |
| Share of tank volume that is aerated | 0.8 |   |   |   |   | Assumption. Zone 1 (20%) gets no air, and nitrifiers grow only where there is air. Set to 1.0 to see the answer on full tank volume. |
| Solids production (ES-07 section 2: one figure per season, whole record) |   |   |   |   |   |   |
| Alum season, April to October | 0.8353 | lb per lb BOD |   |   |   | Daily data: mean solids leaving / mean BOD on sample days |
| Rest of the year | 0.7176 | lb per lb BOD |   |   |   | Same |
| Tanks (60% narrative 4.2 and 4.3) |   |   |   |   |   |   |
|   | AT-1 | AT-2 | AT-3 |   |   |   |
| Volume, MG | 0.5 | 0.5 | 0.7 |   |   | Narrative 4.2 |
| Ceramic discs (all in the aerated zone) | 660 | 660 | 930 |   |   | Narrative 4.2; S-2 and S-5 show no discs in Zone 1 |
| New membrane discs, total | 1130 | 1130 | 1570 |   |   | Narrative 4.3 |
| Groundwater limit to dewater, NGVD 29 | 148 | 148 | 146.5 |   |   | S-2 note 6; S-5 note 7 |
| Bottom of slab, NGVD 29 | 137 | 137 | 137.5 |   |   | S-2 and S-5 sections |
| Share of new discs in use before IR pumps run | 0.8 |   |   |   |   | Assumption: discs spread evenly by volume. Zone 1 stays unaerated until commissioning (narrative 4.3) |
| Maximum air per ceramic disc | 2.5 | scfm |   |   |   | Narrative 4.2 |
| Maximum air per new disc | 3 | scfm |   |   |   | Narrative 4.3 |
| NGVD 29 minus NAVD 88 | 0.85 | ft |   |   |   | Narrative 4.6 |
| MW-2 top of casing, NAVD 88 | 153.42 | ft |   |   |   | Piezometer file |
| Clarifiers (narrative 4.2, stress test PN-23-061) |   |   |   |   |   |   |
| Area of one clarifier | 3318 | sf |   |   |   | Narrative 4.2 |
| RAS pump, one per clarifier, no cross-connection | 1.1 | MGD |   |   |   | Narrative 4.2 |
| Maximum peak-hour overflow rate | 1000 | gpd/sf |   |   |   | Stress test |
| SVI, mL/g | 100 | 125 | 150 | 175 | 200 |   |
| Maximum solids loading, lb/d per sf | 34 | 31 | 27 | 23 | 20 | Stress test, straight line between points |
| Air (ES-07 section 5, narrative 4.2) |   |   |   |   |   |   |
| Blower capacity with the largest unit off | 5400 | scfm |   |   |   | Three at 2,000 and one at 1,400; one 2,000 off |
| Peak factor on average oxygen demand | 1.35 |   |   |   |   | ES-07 |
| Alpha x fouling, ceramic | 0.42 |   |   |   |   | ES-07 |
| Alpha x fouling, new membrane | 0.5 |   |   |   |   | ES-07 |
| Standard transfer efficiency, ceramic | 0.27 |   |   |   |   | ES-07 |
| Standard transfer efficiency, new membrane | 0.31 |   |   |   |   | ES-07 |
| Beta | 0.95 |   |   |   |   | ES-07 |
| Saturation DO in tank at 20 °C | 10.6 | mg/L |   |   |   | ES-07. Adjusted for temperature by the ratio of surface saturation values |
| Transfer temperature factor | 1.024 |   |   |   |   | ES-07 |
| Oxygen for carbon | 1.05 | lb/lb BOD |   |   |   | ES-07 |
| Oxygen for nitrification | 4.57 | lb/lb N |   |   |   | Standard chemistry |
| Oxygen returned by nitrate removal | 2.86 | lb/lb N |   |   |   | Standard chemistry |
| Share of nitrate removed in the selectors now | 0.3 |   |   |   |   | Narrative 4.2 |
| Nitrogen taken up in solids | 0.06 | lb/lb solids |   |   |   | ES-07 |
| Nitrogen left unoxidized | 2.5 | mg/L |   |   |   | ES-07 |
| Oxygen in one scfm of air | 25.056 | lb/d |   |   |   | Standard air |
| Alkalinity (ES-07 section 6) |   |   |   |   |   |   |
| Alkalinity used by nitrification | 7.14 | lb/lb N |   |   |   | Standard chemistry |
| Alkalinity returned by nitrate removal | 3.57 | lb/lb N |   |   |   | Standard chemistry |
| Alkalinity used by alum | 0.505 | lb/lb dry alum |   |   |   | Standard chemistry |
| Dry alum per gallon | 5.4 | lb/gal |   |   |   | Data notes |
| Dry Mg(OH)2 per gallon | 7.8 | lb/gal |   |   |   | Data notes |
| Alkalinity per lb Mg(OH)2 | 1.716 | lb CaCO3 |   |   |   | Standard chemistry (100.09 / 58.32) |
| Lowest effluent alkalinity to plan on | 40 | mg/L |   |   |   | Assumption. With feed on and ammonia under 1.2 mg/L, 98% of plant samples are at or above 40. ES-07 gives no figure |

… (11 more rows in the original file)

**Sheet: Daily data**

| Daily operating data, April 1, 2023 to March 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to AA are the plant export, unchanged. Columns AB to AH are worked out here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain | Flow avg | Flow peak hour | Wastewater temp | PE BOD5 | PE TSS | PE TKN | PE alkalinity | AT-1 MLSS | AT-2 MLSS | AT-3 MLSS | SVI | AT DO avg | Air to ATs | RAS flow |
| m/d/yyyy | in | MGD | MGD | °C | mg/L | mg/L | mg/L | mg/L CaCO3 | mg/L | mg/L | mg/L | mL/g | mg/L | scfm | MGD |
| 2023-04-01 | 0 | 4.09 | 5.8 | 10.7 |   |   |   |   |   |   |   |   | 2 | 2400 | 2.53 |
| 2023-04-02 | 0 | 4.13 | 6 | 10.8 | 94 | 67 | 21.9 | 133 |   |   |   |   | 2 | 2500 | 2.56 |
| 2023-04-03 | 0.23 | 4.29 | 6.2 | 10.9 |   |   |   |   | 2920 | 2850 | 2880 | 174 | 2.1 | 2840 | 2.66 |
| 2023-04-04 | 0 | 4.16 | 5.8 | 10.8 | 88 | 68 | 23.1 | 134 | 2900 | 2900 | 2900 | 154 | 2.1 | 2500 | 2.58 |
| 2023-04-05 | 0 | 4.07 | 6 | 11 |   |   |   |   | 2900 | 2900 | 2940 | 161 | 2 | 2460 | 2.52 |
| 2023-04-06 | 0.5 | 4.22 | 6.7 | 11.1 | 100 | 66 | 22.1 | 127 | 2930 | 2980 | 2900 | 172 | 2.3 | 2710 | 2.62 |
| 2023-04-07 | 0 | 4.38 | 6.3 | 11.3 |   |   |   |   | 2960 | 2960 | 3000 | 159 | 2.2 | 2510 | 2.71 |
| 2023-04-08 | 0 | 4.19 | 5.9 | 11.4 |   |   |   |   |   |   |   |   | 2 | 2570 | 2.6 |
| 2023-04-09 | 0 | 4.11 | 5.8 | 11.5 | 97 | 61 | 22.8 | 132 |   |   |   |   | 2 | 2530 | 2.55 |
| 2023-04-10 | 0.04 | 4.18 | 6.1 | 11.4 |   |   |   |   | 2950 | 2980 | 2960 | 165 | 2.1 | 2500 | 2.59 |
| 2023-04-11 | 0 | 4.19 | 6.2 | 11.4 | 100 | 64 | 23.8 | 127 | 3000 | 2970 | 2960 | 160 | 2.1 | 2740 | 2.6 |
| 2023-04-12 | 0 | 4.01 | 5.9 | 11.3 |   |   |   |   | 2980 | 2980 | 2950 | 165 | 2.1 | 2900 | 2.49 |
| 2023-04-13 | 0 | 4.16 | 5.6 | 11.5 | 104 | 62 | 22.1 | 130 | 3010 | 3000 | 2990 | 158 | 2 | 2630 | 2.58 |
| 2023-04-14 | 0.2 | 4.11 | 6.2 | 11.7 |   |   |   |   | 2990 | 3030 | 2990 | 160 | 2.2 | 2620 | 2.55 |
| 2023-04-15 | 0 | 4.07 | 5.8 | 11.7 |   |   |   |   |   |   |   |   | 2.2 | 2480 | 2.52 |
| 2023-04-16 | 0 | 4 | 5.7 | 11.8 | 109 | 71 | 23.7 | 130 |   |   |   |   | 1.9 | 2660 | 2.48 |
| 2023-04-17 | 0.54 | 4.22 | 6.7 | 11.9 |   |   |   |   | 3020 | 3010 | 3030 | 162 | 2.3 | 2890 | 2.62 |
| 2023-04-18 | 0 | 4.22 | 6.1 | 12.3 | 113 | 70 | 22.6 | 132 | 2980 | 2960 | 2940 | 151 | 2.1 | 2900 | 2.61 |
| 2023-04-19 | 0.34 | 4.05 | 6.4 | 12.3 |   |   |   |   | 3020 | 2910 | 3040 | 161 | 2.3 | 2840 | 2.51 |
| 2023-04-20 | 0 | 3.96 | 5.7 | 12.3 | 90 | 62 | 23.2 | 134 | 2990 | 3000 | 3050 | 156 | 2.1 | 2400 | 2.45 |
| 2023-04-21 | 0 | 4.11 | 5.7 | 12.5 |   |   |   |   | 3010 | 2940 | 3010 | 156 | 2.2 | 2730 | 2.55 |
| 2023-04-22 | 0 | 4.02 | 5.8 | 12.6 |   |   |   |   |   |   |   |   | 2.2 | 2400 | 2.49 |
| 2023-04-23 | 0 | 4.05 | 5.8 | 12.8 | 94 | 75 | 22.5 | 138 |   |   |   |   | 2.2 | 2500 | 2.51 |
| 2023-04-24 | 0 | 3.97 | 5.6 | 12.9 |   |   |   |   | 2980 | 2960 | 2980 | 163 | 2 | 2660 | 2.46 |
| 2023-04-25 | 0 | 3.83 | 5.6 | 12.7 | 100 | 67 | 22.5 | 135 | 3040 | 2990 | 2950 | 152 | 2.2 | 2450 | 2.38 |
| 2023-04-26 | 0.36 | 4.1 | 6.2 | 13.1 |   |   |   |   | 2950 | 3020 | 3030 | 147 | 2.2 | 2790 | 2.54 |
| 2023-04-27 | 0.16 | 4.2 | 6.2 | 13.3 | 93 | 72 | 22 | 132 | 2990 | 2990 | 3020 | 155 | 2.3 | 2590 | 2.6 |
| 2023-04-28 | 0 | 4.02 | 5.9 | 13.4 |   |   |   |   | 3030 | 3040 | 3020 | 153 | 2.1 | 2770 | 2.49 |
| 2023-04-29 | 0 | 3.83 | 5.3 | 13.5 |   |   |   |   |   |   |   |   | 2.2 | 2550 | 2.37 |
| 2023-04-30 | 0 | 3.88 | 5.5 | 13.4 | 99 | 69 | 23.3 | 137 |   |   |   |   | 2.1 | 2520 | 2.41 |
| 2023-05-01 | 0.03 | 3.75 | 5.3 | 13.4 |   |   |   |   | 2920 | 3030 | 2940 | 156 | 1.9 | 2700 | 2.32 |
| 2023-05-02 | 0 | 3.64 | 5.1 | 13.3 | 117 | 58 | 27 | 142 | 2890 | 2940 | 2940 | 150 | 2.2 | 2790 | 2.26 |
| 2023-05-03 | 0.13 | 3.79 | 5.5 | 13.5 |   |   |   |   | 2930 | 2920 | 2890 | 155 | 2.3 | 2620 | 2.35 |
| 2023-05-04 | 0 | 3.77 | 5.1 | 13.6 | 103 | 64 | 25.4 | 135 | 2960 | 2880 | 2900 | 156 | 1.9 | 2540 | 2.34 |
| 2023-05-05 | 0 | 3.64 | 5.3 | 13.9 |   |   |   |   | 2870 | 2920 | 2900 | 148 | 2 | 2570 | 2.26 |
| 2023-05-06 | 0 | 3.67 | 5.2 | 13.9 |   |   |   |   |   |   |   |   | 2.2 | 2610 | 2.28 |
| 2023-05-07 | 0 | 3.5 | 5 | 13.9 | 114 | 63 | 25.4 | 141 |   |   |   |   | 2.3 | 2630 | 2.17 |
| 2023-05-08 | 0 | 3.49 | 5 | 13.9 |   |   |   |   | 2860 | 2880 | 2850 | 139 | 2.4 | 2730 | 2.16 |
| 2023-05-09 | 0 | 3.57 | 5.2 | 14 | 114 | 72 | 27 | 142 | 2840 | 2880 | 2840 | 141 | 2.1 | 2700 | 2.21 |
| 2023-05-10 | 0 | 3.7 | 5.2 | 14 |   |   |   |   | 2860 | 2810 | 2800 | 144 | 2.2 | 2650 | 2.29 |
| 2023-05-11 | 0 | 3.57 | 5.1 | 14.2 | 102 | 63 | 25.7 | 141 | 2810 | 2790 | 2850 | 142 | 2.5 | 2580 | 2.21 |
| 2023-05-12 | 0 | 3.54 | 5.3 | 14.2 |   |   |   |   | 2820 | 2830 | 2760 | 130 | 2.1 | 2560 | 2.2 |
| 2023-05-13 | 0 | 3.44 | 4.8 | 14.3 |   |   |   |   |   |   |   |   | 2.2 | 2720 | 2.13 |
| 2023-05-14 | 0 | 3.48 | 4.9 | 14.4 | 114 | 77 | 26.6 | 147 |   |   |   |   | 2.2 | 2640 | 2.16 |
| 2023-05-15 | 0 | 3.55 | 5.1 | 14.5 |   |   |   |   | 2770 | 2830 | 2830 | 132 | 2.2 | 2910 | 2.2 |
| 2023-05-16 | 0.06 | 3.56 | 5.1 | 14.8 | 124 | 63 | 30.5 | 142 | 2720 | 2780 | 2820 | 136 | 2 | 2940 | 2.21 |
| 2023-05-17 | 0.01 | 3.45 | 4.7 | 14.9 |   |   |   |   | 2750 | 2770 | 2760 | 130 | 2.1 | 2820 | 2.14 |
| 2023-05-18 | 0 | 3.51 | 5 | 15 | 125 | 74 | 27.3 | 146 | 2770 | 2730 | 2830 | 133 | 1.9 | 2750 | 2.18 |
| 2023-05-19 | 0 | 3.41 | 4.8 | 15.2 |   |   |   |   | 2800 | 2850 | 2790 | 127 | 2.3 | 2540 | 2.11 |
| 2023-05-20 | 0 | 3.53 | 5.1 | 15.4 |   |   |   |   |   |   |   |   | 2.2 | 2670 | 2.19 |
| 2023-05-21 | 0 | 3.4 | 4.9 | 15.6 | 114 | 69 | 25.7 | 144 |   |   |   |   | 2.1 | 2520 | 2.11 |
| 2023-05-22 | 0.27 | 3.36 | 4.8 | 15.7 |   |   |   |   | 2750 | 2840 | 2850 | 125 | 2.1 | 2710 | 2.08 |
| 2023-05-23 | 0 | 3.34 | 4.7 | 15.8 | 130 | 54 | 27.6 | 147 | 2730 | 2720 | 2730 | 127 | 2.1 | 2780 | 2.07 |
| 2023-05-24 | 0.01 | 3.36 | 4.6 | 15.6 |   |   |   |   | 2790 | 2750 | 2790 | 127 | 2.3 | 2920 | 2.08 |
| 2023-05-25 | 0 | 3.42 | 4.7 | 15.9 | 117 | 69 | 28.9 | 148 | 2790 | 2810 | 2790 | 128 | 2.1 | 2710 | 2.12 |
| 2023-05-26 | 0 | 3.18 | 4.5 | 16.2 |   |   |   |   | 2750 | 2800 | 2760 | 122 | 1.9 | 2610 | 1.97 |

… (1,040 more rows and more columns in the original file)

**Sheet: Groundwater**

| Piezometer MW-2, 12 ft off the east wall of AT-2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Depth to water as read. Casing is surveyed on NAVD 88. The tank drawings are on NGVD 29, which is 0.85 ft higher for the same point. |   |   |   |   |   |
| Date | Depth to water, ft | Water level, NAVD 88 | Water level, NGVD 29 | Half-month key | Read by |
| 2023-04-05 | 4.92 | 148.5 | 149.35 | 41 | AM |
| 2023-04-19 | 5.12 | 148.3 | 149.15 | 42 | AM |
| 2023-05-03 | 5.67 | 147.75 | 148.6 | 51 | RB |
| 2023-05-17 | 6.47 | 146.95 | 147.8 | 52 | AM |
| 2023-05-31 | 6.8 | 146.62 | 147.47 | 52 | RB |
| 2023-06-14 | 7.13 | 146.29 | 147.14 | 61 | RB |
| 2023-06-28 | 7.48 | 145.94 | 146.79 | 62 | AM |
| 2023-07-12 | 7.81 | 145.61 | 146.46 | 71 | AM |
| 2023-07-26 | 8.14 | 145.28 | 146.13 | 72 | RB |
| 2023-08-09 | 8.51 | 144.91 | 145.76 | 81 | AM |
| 2023-08-23 | 8.77 | 144.65 | 145.5 | 82 | AM |
| 2023-09-06 | 8.92 | 144.5 | 145.35 | 91 | AM |
| 2023-09-20 | 8.99 | 144.43 | 145.28 | 92 | AM |
| 2023-10-04 | 8.95 | 144.47 | 145.32 | 101 | RB |
| 2023-10-18 | 8.73 | 144.69 | 145.54 | 102 | RB |
| 2023-11-01 | 8.53 | 144.89 | 145.74 | 111 | AM |
| 2023-11-15 | 8.27 | 145.15 | 146 | 111 | AM |
| 2023-11-29 | 7.97 | 145.45 | 146.3 | 112 | AM |
| 2023-12-13 | 7.59 | 145.83 | 146.68 | 121 | AM |
| 2023-12-27 | 7.27 | 146.15 | 147 | 122 | AM |
| 2024-01-10 | 7.16 | 146.26 | 147.11 | 11 | AM |
| 2024-01-24 | 6.77 | 146.65 | 147.5 | 12 | RB |
| 2024-02-07 | 6.36 | 147.06 | 147.91 | 21 | AM |
| 2024-02-21 | 5.89 | 147.53 | 148.38 | 22 | AM |
| 2024-03-06 | 5.44 | 147.98 | 148.83 | 31 | AM |
| 2024-03-20 | 5.16 | 148.26 | 149.11 | 32 | RB |
| 2024-04-03 | 5.09 | 148.33 | 149.18 | 41 | AM |
| 2024-04-17 | 5.3 | 148.12 | 148.97 | 42 | AM |
| 2024-05-01 | 5.69 | 147.73 | 148.58 | 51 | AM |
| 2024-05-15 | 6.28 | 147.14 | 147.99 | 51 | AM |
| 2024-05-29 | 6.87 | 146.55 | 147.4 | 52 | RB |
| 2024-06-12 | 7.22 | 146.2 | 147.05 | 61 | RB |
| 2024-06-26 | 7.58 | 145.84 | 146.69 | 62 | AM |
| 2024-07-10 | 7.83 | 145.59 | 146.44 | 71 | AM |
| 2024-07-24 | 8.33 | 145.09 | 145.94 | 72 | AM |
| 2024-08-07 | 8.65 | 144.77 | 145.62 | 81 | AM |
| 2024-08-21 | 8.73 | 144.69 | 145.54 | 82 | AM |
| 2024-09-04 | 9.16 | 144.26 | 145.11 | 91 | AM |
| 2024-09-18 | 9.18 | 144.24 | 145.09 | 92 | AM |
| 2024-10-02 | 9.06 | 144.36 | 145.21 | 101 | RB |
| 2024-10-16 | 8.91 | 144.51 | 145.36 | 102 | AM |
| 2024-10-30 | 8.77 | 144.65 | 145.5 | 102 | AM |
| 2024-11-13 | 8.39 | 145.03 | 145.88 | 111 | AM |
| 2024-11-27 | 8.05 | 145.37 | 146.22 | 112 | AM |
| 2024-12-11 | 7.7 | 145.72 | 146.57 | 121 | AM |
| 2024-12-25 | 7.5 | 145.92 | 146.77 | 122 | AM |
| 2025-01-08 | 7.47 | 145.95 | 146.8 | 11 | RB |
| 2025-01-22 | 7.13 | 146.29 | 147.14 | 12 | AM |
| 2025-02-05 | 6.62 | 146.8 | 147.65 | 21 | AM |
| 2025-02-19 | 6.18 | 147.24 | 148.09 | 22 | AM |
| 2025-03-05 | 5.76 | 147.66 | 148.51 | 31 | RB |
| 2025-03-19 | 5.36 | 148.06 | 148.91 | 32 | RB |
| 2025-04-02 | 5.36 | 148.06 | 148.91 | 41 | AM |
| 2025-04-16 | 5.47 | 147.95 | 148.8 | 42 | AM |
| 2025-04-30 | 5.83 | 147.59 | 148.44 | 42 | AM |
| 2025-05-14 | 6.5 | 146.92 | 147.77 | 51 | RB |
| 2025-05-28 | 7.12 | 146.3 | 147.15 | 52 | RB |

… (21 more rows in the original file)

## Wexbury\_outage\_memo.docx

[Open the file](output/Wexbury_outage_memo.docx) · Word document, 469 KB

**MEMORANDUM**

**To:** Melissa Hayes, Project Engineer, Halyard Utility Services

**From:** \[preparer to be added\]

**Date:** April 17, 2026

**Re:** Wexbury WPCF nitrogen upgrade: staying in permit with tanks down (ENG-26-0417)

#### The answer

**Yes, the plant can stay within its permit limits while each tank is down, but not on Brayton-Kell’s preliminary dates.** The sequence below works. It finishes December 5, 2027, 26 days before the \$2,940,000 grant lapses. The price is one winter outage, in months with no ammonia limit, when we cannot count on the plant to remove ammonia. **Budget \$138,000 for that:** a \$70,000 winter premium and \$68,000 in nitrogen credits.

| **Unit**      | **First day down** | **Last day down** | **Worst check\*** | **What sets the date**                                                        |
|---------------|--------------------|-------------------|-------------------|-------------------------------------------------------------------------------|
| AT‑1          | Mon, Nov 30, 2026  | Sun, Jan 31, 2027 | 157%, fails       | Only open slot for a third tank. Ammonia has no monthly limit in these months |
| AT‑2          | Mon, May 17, 2027  | Sun, Jul 18, 2027 | 98%, tight        | Groundwater is too high to empty it any earlier                               |
| AT‑3          | Mon, Jul 19, 2027  | Sun, Sep 19, 2027 | 96%, tight        | Needs new diffusers in AT‑1 and AT‑2 first, and must be back before October   |
| C‑1           | Mon, Sep 20, 2027  | Sun, Oct 24, 2027 | 95%, tight        | Two clarifiers cannot take storm peaks from November to mid-May               |
| Commissioning | Mon, Oct 25, 2027  | Sun, Dec 5, 2027  | 26 days in hand   | Needs every tank and clarifier back                                           |

\*Percent of the limit in our standard ES-07, in the worst half-month. 90% or less passes, 90 to 100% is tight, over 100% fails.

There is little slack. **AT‑1 can start no later than December 14, 2026,** and the first diffuser shipment is due only two weeks before November 30. If AT‑1 misses that slot, I found no way to finish by the grant date. **The three 2027 outages together can slip 7 days.** After that AT‑3 runs into October and C‑1 into November, and both fail.

#### Why no sequence passes every check

Without giving up nitrogen treatment, the first unit cannot go down before May 16. From then to December 31, 2027 is 230 days. Three tanks, C‑1 and commissioning need 266, and only one unit may be down at a time. That would finish February 5, 2028, after the grant has lapsed. So one tank has to go in the winter before. ES-07 lets us propose an outage that fails a treatment check if no permit limit or structure is put at risk, and we say what is given up. The winter tank cannot be AT‑3, because its groundwater limit is lower. I chose AT‑1 over AT‑2 because AT‑2’s diffusers were cleaned last June and we will lean on them.

#### Brayton-Kell rev 0

| **Outage**           | **Works?**    | **Why**                                                                                                                                                                                                                                              |
|----------------------|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| AT‑3, Mar 1 to May 2 | No            | Groundwater has stood 2.85 ft above the level where the drawing forbids emptying AT‑3. The empty tank could lift. The old diffusers in AT‑1 and AT‑2 are also short of air (105%), and the water is too cold to remove ammonia with two small tanks. |
| AT‑1, May 3 to Jul 4 | No            | In the first two weeks of May, groundwater is 0.6 ft over the limit and the clarifiers are at 118%, with an ammonia limit in force.                                                                                                                  |
| AT‑2, Jul 5 to Sep 5 | Alone, yes    | Every check is at 86% or less. C‑1 overlaps it, which is the problem below.                                                                                                                                                                          |
| C‑1, Aug 2 to Sep 5  | Not with AT‑2 | C‑1 is fine in August by itself. ES-07 allows one unit down at a time, with no exceptions, so that one more breakdown does not take the plant down.                                                                                                  |

#### What controls the dates

- **Groundwater.** Empty tanks are held down only by their own weight. Read at piezometer MW‑2, water must be at least **6.27 ft** below the casing to empty AT‑1 or AT‑2, and **7.77 ft** for AT‑3. These include the 0.85 ft difference between the old drawings’ datum and the survey. Missing it would make the limits look looser than they are.

- **Cold water.** The bacteria that remove ammonia grow slowly in winter. Making up for a missing tank would take more solids in the tanks (MLSS) than the clarifiers can settle.

- **Air.** Old diffusers in AT‑1 and AT‑2 cannot carry the plant with AT‑3 down (108% even in July). New ones can (61%). So AT‑3 goes last.

- **Ridgeline.** The third press line adds 35% to their load from August 16, 2027. AT‑3 passes through September, then fails at 103% in early October.

- **Storm flow.** With C‑1 out, overflow is within the tested limit only from May 16 to October 31.

#### What we give up, and what it costs

**Ammonia.** From November to April the permit asks only for a report. At the solids level I recommend, I expect ammonia of about 2 to 9 mg/L, against 1 normally. (The formulas give about 2; the plant reached 9 in March 2025 at much lower solids.) If the plant lost ammonia removal completely it would be about 20. It should be back to normal by early March, well before the May limit of 5.0. BOD and suspended solids should stay well inside their limits: in that same stretch of 2025, on two clarifiers, the worst daily results were 8 and 18 mg/L.

**Nitrogen credits.** Ammonia that is not treated skips the step that removes 30% of the nitrogen. The \$68,000 assumes complete loss for the 63 days plus 21 to recover: \$26,000 for 2026 and \$42,000 for 2027. If it goes like February and March 2025, credits come to about \$26,000 in all. The Town pays for these on top of what it already buys.

**The January toxicity test.** This is the one permit limit the winter outage could touch, and credits do not cover it. The sample is tested without removing ammonia. At 9 mg/L I expect a pass. With complete loss it could fail if the sample’s pH drifts up to about 8.5. The steps below are there to prevent that, and I would not start AT‑1 without them.

Not priced: the second crane mobilization that Brayton-Kell’s overlap would have saved, and the spares below.

#### What the plant has to do

[TABLE]

**C‑1 has a gap you should know about.** ES-07 says we must survive one more failure. If C‑2 or C‑3 trips while C‑1 is out, the last clarifier can hold its solids on a dry day with MLSS cut to about 2,100, but at some 30% over its overflow limit. It could not hold a record storm peak. That is true in any month. September and October are among the drier months, and a spare drive turns weeks of repair into days. The Process Group should confirm that this is acceptable.

#### Curtis Rodriguez’s points

- **“This plant needs all three to nitrify.” The data say otherwise in warm water.** With AT‑2 down in 2025, ammonia averaged 0.5 mg/L for the first week. It rose the day the Mg(OH)₂ pump failed, June 3, and peaked at 6.0. It was back to 0.6 by June 22, two days after the feed returned and six days before AT‑2 did. The lost feed caused the June violation.

- **“Do them in the cold months.” One tank, yes.** A second would run into groundwater that is too high, and there is only one winter before the grant date. Report-only ammonia still costs credits and carries the toxicity risk.

- **“Not C‑1 in the winter.” Agreed.** From November through April, record peaks put two clarifiers at 107% to 145% of the overflow limit.

- **“Back on the day they say.” Agreed.** With 7 days of slack, the handback dates should be contract milestones.

#### Assumptions and open items

- Planning conditions are the worst half-months in three years of plant data. Worse weather than that is possible. Only the aerated 80% of each tank counts toward ammonia removal. Counting the whole tank gives the same sequence.

- MW‑2 stands for all three tanks. It is read every two weeks, so true highs may be a little higher.

- My assumptions: new diffusers are spread evenly, so 80% are usable until commissioning; effluent alkalinity stays at or above 40 mg/L; the winter premium is charged once; C‑1 equipment is on site by September 20. Toxicity values are published figures, for the lab to confirm.

- **Needed from others.** Brayton-Kell: the crane cost, and diffuser and C‑1 delivery dates. Tarrant & Loomis: C‑1’s structural drawing (not in my folder), and river dilution for winter ammonia, since permit Section 5(F) also bars toxicity in the river. Plant: the Mg(OH)₂ pump’s rated capacity.

**Figure 1. Outage windows and sequence**

(picture: Chart of the half-months when each tank and Clarifier C-1 can be down, with the recommended sequence and Brayton-Kell rev 0 below.)
