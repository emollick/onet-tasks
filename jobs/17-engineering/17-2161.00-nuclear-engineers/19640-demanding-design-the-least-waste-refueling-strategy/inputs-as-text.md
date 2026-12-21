# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Congaree\_letter\_CFF-TS1-26-031.pdf

[Open the file](inputs/Congaree_letter_CFF-TS1-26-031.pdf) · PDF, 4 KB

```
CFF-TS1-26-031
Page 1
Congaree Fuel Fabrication, LLC
1180 Old State Road, Cayce, SC 29033
June 24, 2026     Ref: CFF-TS1-26-031
Stephanie Rogers
Calusa Nuclear Fuel Cooperative, Inc.
Tolomato Unit 1: reload supply for Cycles 30 onward and return of discharged assemblies
Dear Stephanie,
This answers your questions of June 11.
1. Enrichment
Our Cayce line and the shipping package for finished fuel are licensed to 5.0 w/o U-235. With the
manufacturing tolerance of 0.05 w/o, the highest nominal enrichment we can accept on an order is 4.95 w/o.
We expect to offer fuel up to 6.50 w/o nominal for delivery from January 2031, subject to our own licenses.
The customer is responsible for its own plant, storage and transport approvals. The lead rod burnup limit for
this fuel is the same as for the current product, 62 GWd/MTU. We have a higher limit in development but no
approval date that I could honestly give you.
2. Ordering
Reload quantity and enrichment are nominated together, in writing, no later than 18 months before the fuel is
due on site. After nomination, quantity cannot be changed and enrichment can move by no more than 0.05
w/o. Reloads that have not been nominated are open, and there is no minimum quantity. Cycle 30 fuel is due
on site in February 2028.
3. Returning discharged assemblies to the core
We will support the return of previously discharged assemblies on these conditions:
Item
Condition
Fuel type
Type C only. Types A and B have different grids and are not hydraulically compatible
with the present core.
Condition
Sound. No failed rods and no structural damage.
Burnup when discharged
No more than 30 GWd/MTU, assembly average.
Location
In the pool. Assemblies that have been dried and sealed in a canister are excluded.
Time out of the reactor
No more than 15 years from discharge to the start-up of the cycle in which the assembly
is returned.
Further use
One more cycle, then permanent discharge. The 62 GWd/MTU lead rod limit continues
to apply.
We have not reviewed your inventory against this list. Reconstitution of failed assemblies is available but
we would not quote it for quantities this small.
Sincerely,
Jesse Simpson
Jesse Simpson
Account Engineer, PWR Reloads
```

## MN-07\_rev3\_batch\_reload\_model.docx

[Open the file](inputs/MN-07_rev3_batch_reload_model.docx) · Word document, 38 KB

#### Methods Note MN-07

**Batch reload model for multi-cycle fuel planning, 157-assembly cores**

Calusa Nuclear Fuel Cooperative, Inc. Rev 3, 14 November 2025 Author: M. Jordan Reviewed: S. Brooks

##### 1. Use

This is the co-op’s method for scoping reload quantities and enrichments several cycles ahead. It treats each batch as one average assembly. It is not a licensing method, and does not replace the three-dimensional core design done for each reload.

##### 2. Reactivity of a batch

For a batch of initial enrichment e (w/o U-235) at burnup B (GWd/MTU), hot full power, equilibrium xenon, no soluble boron:

*ρ(e, B) = (0.361 − 0.567 / e) − (0.0030 + 0.0144 / e) · B*

ρ is a fraction, so 0.0100 is 1.00% Δρ. The fit comes from lattice depletion at constant power with no shutdown periods. The residual penalty of burnable absorbers is included. Range: e from 3.0 to 6.5 w/o, B up to 65 GWd/MTU.

##### 3. Power sharing

Each assembly has a weight w that depends on where it is in its life:

| Assembly                                  | Weight w |
|-------------------------------------------|----------|
| First cycle (fresh)                       | 1.25     |
| Second cycle                              | 1.12     |
| Third cycle                               | 0.55     |
| Returned from the pool for one more cycle | 0.80     |

The relative power of an assembly in batch i, and the burnup it gains in the cycle, are:

*P_(i) = w_(i) / \[ Σ n_(j) w_(j) / 157 \] ΔB_(i) = P_(i) · B_(C)*

where n is the number of assemblies and B with subscript C is the core average cycle burnup, EFPD × 2,775 MW ÷ 72.06 MTU ÷ 1,000. Weights are held constant through the cycle.

##### 4. Core reactivity at end of cycle

*ρ_(core) = Σ n_(i) P_(i) ρ(e_(i), B_(i)) / 157, with B_(i) at end of cycle*

The cycle makes its energy at full power if ρ_(core) is at least the required value ρ_(req).

##### 5. Setting the required reactivity for a plant

ρ_(req) covers leakage and the bias of the method, and differs between plants. Work out ρ_(core) at shutdown for each of the last eight completed cycles. Restate each to the same reference condition: full power, all rods out, 10 ppm boron. ρ_(req) is the average of the eight plus an allowance of 0.15% Δρ for prediction error.

Running below full power at the end of a cycle is worth 0.022% Δρ for each 1% of rated power. The same credit may be taken in planning where a coastdown is permitted.

##### 6. Lead rod burnup

Multiply batch-average burnup by the highest ratio of lead rod to batch average seen at the plant in the last eight completed cycles. Take the ratio separately for fuel ending its second and its third cycle. Use the second-cycle ratio for returned assemblies. The ratios already contain the calculation allowance, so compare the result directly with the licensed limit, for every batch and every cycle.

##### 7. Core make-up

- All fresh fuel stays in for its second cycle.

- Third-cycle assemblies come from the batch that has just finished its second cycle. The rest of that batch is discharged.

- No assembly is planned for a fourth cycle.

- A returned assembly runs for one cycle and is then discharged.

##### 8. Limits of the method

The weights were fitted to reloads of 52 to 80 fresh assemblies. Outside that range radial peaking changes and the weights no longer hold, so do not plan reloads outside it. Enrichments are ordered in steps of 0.05 w/o.

##### Revision history

| Rev | Date     | Change                                                         |
|-----|----------|----------------------------------------------------------------|
| 1   | May 2019 | First issue                                                    |
| 2   | Aug 2022 | Weights refitted; third-cycle weight reduced from 0.62 to 0.55 |
| 3   | Nov 2025 | Fit extended to 6.5 w/o. Section 6 separated by cycle          |

## MPA\_letter\_to\_Calusa\_2026-07-08.pdf

[Open the file](inputs/MPA_letter_to_Calusa_2026-07-08.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Matanzas Power Agency
Page 1
MATANZAS POWER AGENCY
Owner and licensee, Tolomato Station Unit 1  |  410 Malaga Landing, St. Augustine, FL 32084
July 8, 2026
Susan Brooks
Director, Fuel Cycle Engineering
Calusa Nuclear Fuel Cooperative, Inc.
Miami, Florida
Re: Spent fuel and waste through the end of the Unit 1 license
Dear Susan,
The Board voted in June not to seek a further license renewal for Tolomato Unit 1. The unit will run
until midnight on October 31, 2044 and then shut down for good. Everything it has made and not
shipped will still be in St. Johns County the next morning. The Board would like that pile to be as small
as we can reasonably make it, and has asked for one refueling strategy for Cycles 30 through 40 that it
can adopt at its meeting on August 27, 2026. Cycle 29 fuel is bought and is not up for discussion.
Two ideas have been put to us with some enthusiasm. One director was told at a conference that going
to 24-month cycles would cut our waste by about a quarter. Another has read that the new
higher-enrichment fuel does the same. I need to know whether either is true for us.
What the strategy has to live with
1. Output. We will not shorten the life of the unit or run it below full power to make less waste. Our
members have contracted for the energy. The requirements are in the table below.
2. Outage seasons. Refueling is in spring or fall only. Cycles may be 18 or 24 months, in any mix that
ends on October 31, 2044. From the spring 2028 start of Cycle 30 that leaves 198 months. We do not
have the crews for annual outages.
3. The last cycle. After the last refueling there is no next outage to protect. Dispatch will accept a
coastdown over the final 60 days, ending at no less than 70% power. The last-cycle figures in the table
already allow for the energy given up. No other cycle may plan a coastdown.
Cycle
Full-power days required (EFPD)
18 months, spring start (shuts down in fall)
518
18 months, fall start (shuts down in spring)
490
24 months, either season
684
Last cycle, if 18 months
509, with the coastdown
Last cycle, if 24 months
675, with the coastdown
4. Licensing. We have budgeted for no fuel-related license amendments before 2031. If you think one
is worth having after that, tell us which and why, but the strategy we adopt in August cannot depend on
it.

--- page 2 of 2 ---
Matanzas Power Agency
Page 2
Cost matters, and we will price whatever you recommend separately. Please do not let it hold up the
engineering.
My Board members are engineers, lawyers and one retired shrimp-boat captain. They read carefully
and they do not like being sold things. Please tell them plainly what the strategy will and will not do.
With thanks,
Andrea Lane
Andrea Lane
General Manager
cc: F. Peterson, B. West, B. Griffin (Tolomato Station)
```

## TS1\_LLW\_shipments\_2013-2025.csv

[Open the file](inputs/TS1_LLW_shipments_2013-2025.csv) · CSV table, 18 KB

| manifest\_no | ship\_date | waste\_stream | nrc\_class | container | volume\_ft3 | activity\_MBq | origin | remarks |
|---|---|---|---|---|---|---|---|---|
| TS1-13-001 | 2013-01-09 | Dry active waste | A | B-25 box | 96 | 8 | OPS |   |
| TS1-13-002 | 2013-03-14 | Spent resin | A | HIC, 8-120 liner | 104 | 3077 | OPS |   |
| TS1-13-003 | 2013-03-17 | Dry active waste | A | B-25 box | 96 | 12 | OPS |   |
| TS1-13-004 | 2013-04-02 | Spent resin | A | HIC, 8-120 liner | 104 | 764 | OPS |   |
| TS1-13-005 | 2013-04-23 | Cartridge filters | B | HIC, 3-55 liner | 30 | 6460 | OPS |   |
| TS1-13-006 | 2013-05-17 | Dry active waste | A | B-25 box | 192 | 23 | RF19 |   |
| TS1-13-007 | 2013-05-31 | Dry active waste | A | B-25 box | 288 | 12 | RF19 |   |
| TS1-13-008 | 2013-06-08 | Dry active waste | A | B-25 box | 288 | 5 | RF19 |   |
| TS1-13-009 | 2013-06-22 | Dry active waste | A | B-25 box | 192 | 12 | RF19 |   |
| TS1-13-010 | 2013-06-25 | Dry active waste | A | B-25 box | 96 | 42 | RF19 |   |
| TS1-13-011 | 2013-06-29 | Spent resin | A | HIC, 8-120 liner | 120 | 7794 | RF19 |   |
| TS1-13-012 | 2013-07-02 | Dry active waste | A | B-25 box | 192 | 48 | RF19 |   |
| TS1-13-013 | 2013-07-09 | Metal, tools and scaffold | A | B-25 box | 96 | 28 | RF19 |   |
| TS1-13-014 | 2013-07-10 | Metal, tools and scaffold | A | B-25 box | 192 | 2 | RF19 |   |
| TS1-13-015 | 2013-07-19 | Dry active waste | A | B-25 box | 96 | 10 | OPS |   |
| TS1-13-016 | 2013-07-29 | Dry active waste | A | B-25 box | 288 | 38 | RF19 |   |
| TS1-13-017 | 2013-07-29 | Dry active waste | A | B-25 box | 192 | 34 | RF19 |   |
| TS1-13-018 | 2013-08-25 | Dry active waste | A | B-25 box | 192 | 6 | OPS |   |
| TS1-13-019 | 2013-08-25 | Spent resin | A | HIC, 8-120 liner | 120 | 3124 | RF19 |   |
| TS1-13-020 | 2013-08-31 | Dry active waste | A | B-25 box | 192 | 6 | OPS |   |
| TS1-13-021 | 2013-09-14 | Spent resin (CVCS) | B | HIC, 8-120 liner | 120 | 75692 | OPS |   |
| TS1-13-022 | 2013-11-11 | Dry active waste | A | B-25 box | 96 | 5 | OPS |   |
| TS1-13-023 | 2013-11-17 | Dry active waste | A | B-25 box | 192 | 2 | OPS |   |
| TS1-14-001 | 2014-01-08 | Dry active waste | A | B-25 box | 96 | 2 | OPS |   |
| TS1-14-002 | 2014-01-28 | Dry active waste | A | B-25 box | 96 | 10 | OPS |   |
| TS1-14-003 | 2014-02-19 | Dry active waste | A | B-25 box | 96 | 13 | OPS |   |
| TS1-14-004 | 2014-03-04 | Spent resin | A | HIC, 8-120 liner | 104 | 988 | OPS |   |
| TS1-14-005 | 2014-04-30 | Dry active waste | A | B-25 box | 192 | 11 | OPS |   |
| TS1-14-006 | 2014-05-07 | Dry active waste | A | B-25 box | 96 | 11 | OPS |   |
| TS1-14-007 | 2014-06-13 | Cartridge filters | B | HIC, 3-55 liner | 30 | 4099 | OPS |   |
| TS1-14-008 | 2014-07-18 | Dry active waste | A | B-25 box | 96 | 3 | OPS |   |
| TS1-14-009 | 2014-07-28 | Dry active waste | A | B-25 box | 96 | 5 | OPS |   |
| TS1-14-010 | 2014-10-29 | Spent resin | A | HIC, 8-120 liner | 104 | 3465 | OPS |   |
| TS1-14-011 | 2014-12-05 | Dry active waste | A | B-25 box | 192 | 6 | RF20 |   |
| TS1-14-012 | 2014-12-16 | Dry active waste | A | B-25 box | 288 | 54 | RF20 |   |
| TS1-14-013 | 2014-12-16 | Spent resin | A | HIC, 8-120 liner | 120 | 4544 | RF20 |   |
| TS1-14-014 | 2014-12-30 | Dry active waste | A | B-25 box | 96 | 7 | RF20 |   |
| TS1-15-001 | 2015-01-11 | Dry active waste | A | B-25 box | 96 | 28 | RF20 |   |
| TS1-15-002 | 2015-01-14 | Dry active waste | A | B-25 box | 192 | 2 | OPS |   |
| TS1-15-003 | 2015-01-19 | Dry active waste | A | B-25 box | 96 | 14 | RF20 |   |
| TS1-15-004 | 2015-01-23 | Dry active waste | A | B-25 box | 192 | 10 | RF20 |   |
| TS1-15-005 | 2015-01-27 | Dry active waste | A | B-25 box | 96 | 5 | OPS |   |
| TS1-15-006 | 2015-01-27 | Dry active waste | A | B-25 box | 192 | 9 | RF20 |   |
| TS1-15-007 | 2015-02-05 | Dry active waste | A | B-25 box | 192 | 34 | RF20 |   |
| TS1-15-008 | 2015-02-05 | Dry active waste | A | B-25 box | 192 | 51 | RF20 |   |
| TS1-15-009 | 2015-02-11 | Dry active waste | A | B-25 box | 288 | 11 | RF20 |   |
| TS1-15-010 | 2015-02-11 | Spent resin | A | HIC, 8-120 liner | 120 | 4467 | RF20 |   |
| TS1-15-011 | 2015-02-13 | Metal, tools and scaffold | A | B-25 box | 96 | 11 | RF20 |   |
| TS1-15-012 | 2015-02-17 | Dry active waste | A | B-25 box | 96 | 8 | OPS |   |
| TS1-15-013 | 2015-02-24 | Metal, tools and scaffold | A | B-25 box | 96 | 15 | RF20 |   |
| TS1-15-014 | 2015-03-21 | Dry active waste | A | B-25 box | 96 | 13 | OPS |   |
| TS1-15-015 | 2015-07-01 | Cartridge filters | B | HIC, 3-55 liner | 24 | 11334 | OPS |   |
| TS1-15-016 | 2015-08-09 | Dry active waste | A | B-25 box | 96 | 6 | OPS |   |
| TS1-15-017 | 2015-09-17 | Dry active waste | A | B-25 box | 192 | 13 | OPS |   |
| TS1-15-018 | 2015-09-24 | Spent resin (CVCS) | C | HIC, 8-120 liner | 120 | 86663 | OPS |   |
| TS1-15-019 | 2015-10-27 | Spent resin | A | HIC, 8-120 liner | 104 | 988 | OPS |   |
| TS1-15-020 | 2015-11-29 | Dry active waste | A | B-25 box | 96 | 10 | OPS |   |
| TS1-15-021 | 2015-12-21 | Spent resin | A | HIC, 8-120 liner | 104 | 2984 | OPS |   |
| TS1-16-001 | 2016-01-28 | Dry active waste | A | B-25 box | 192 | 6 | OPS |   |

… (210 more rows in the original file)

## TS1\_assembly\_inventory\_2026-07-01.csv

[Open the file](inputs/TS1_assembly_inventory_2026-07-01.csv) · CSV table, 126 KB

| assembly\_id | batch | fuel\_type | enrichment\_wo | initial\_kgU | symmetry\_group | cycles\_operated | discharge\_cycle | discharge\_date | burnup\_GWd\_per\_MTU | location | condition | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01A-001 | R01 | A | 2.10 | 459.9 | 01A01 | 2 | 2 | 1988-03-04 | 22.37 | CANISTER 02 | SOUND |   |
| T01A-002 | R01 | A | 2.10 | 459.4 | 01A01 | 1 | 1 | 1986-09-12 | 13.20 | CANISTER 01 | SOUND |   |
| T01A-003 | R01 | A | 2.10 | 459.0 | 01A01 | 1 | 1 | 1986-09-12 | 13.20 | CANISTER 01 | SOUND |   |
| T01A-004 | R01 | A | 2.10 | 459.5 | 01A01 | 1 | 1 | 1986-09-12 | 13.20 | CANISTER 01 | SOUND |   |
| T01A-005 | R01 | A | 2.10 | 460.3 | 01A02 | 1 | 1 | 1986-09-12 | 13.43 | CANISTER 01 | SOUND |   |
| T01A-006 | R01 | A | 2.10 | 459.0 | 01A02 | 1 | 1 | 1986-09-12 | 13.43 | CANISTER 01 | SOUND |   |
| T01A-007 | R01 | A | 2.10 | 458.1 | 01A02 | 1 | 1 | 1986-09-12 | 13.43 | CANISTER 01 | SOUND |   |
| T01A-008 | R01 | A | 2.10 | 459.4 | 01A02 | 1 | 1 | 1986-09-12 | 13.43 | CANISTER 01 | SOUND |   |
| T01A-009 | R01 | A | 2.10 | 459.6 | 01A03 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-010 | R01 | A | 2.10 | 459.9 | 01A03 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-011 | R01 | A | 2.10 | 459.0 | 01A03 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-012 | R01 | A | 2.10 | 458.3 | 01A03 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-013 | R01 | A | 2.10 | 458.7 | 01A04 | 1 | 1 | 1986-09-12 | 13.32 | CANISTER 01 | SOUND |   |
| T01A-014 | R01 | A | 2.10 | 458.4 | 01A04 | 1 | 1 | 1986-09-12 | 13.32 | CANISTER 01 | SOUND |   |
| T01A-015 | R01 | A | 2.10 | 459.5 | 01A04 | 1 | 1 | 1986-09-12 | 13.32 | CANISTER 01 | SOUND |   |
| T01A-016 | R01 | A | 2.10 | 459.3 | 01A04 | 1 | 1 | 1986-09-12 | 13.32 | CANISTER 01 | SOUND |   |
| T01A-017 | R01 | A | 2.10 | 459.4 | 01A05 | 1 | 1 | 1986-09-12 | 13.39 | CANISTER 01 | SOUND |   |
| T01A-018 | R01 | A | 2.10 | 459.9 | 01A05 | 1 | 1 | 1986-09-12 | 13.39 | CANISTER 01 | SOUND |   |
| T01A-019 | R01 | A | 2.10 | 458.3 | 01A05 | 1 | 1 | 1986-09-12 | 13.39 | CANISTER 01 | SOUND |   |
| T01A-020 | R01 | A | 2.10 | 460.0 | 01A05 | 1 | 1 | 1986-09-12 | 13.39 | CANISTER 01 | SOUND |   |
| T01A-021 | R01 | A | 2.10 | 458.1 | 01A06 | 1 | 1 | 1986-09-12 | 13.58 | CANISTER 01 | SOUND |   |
| T01A-022 | R01 | A | 2.10 | 458.6 | 01A06 | 1 | 1 | 1986-09-12 | 13.58 | CANISTER 01 | SOUND |   |
| T01A-023 | R01 | A | 2.10 | 459.5 | 01A06 | 1 | 1 | 1986-09-12 | 13.58 | CANISTER 01 | SOUND |   |
| T01A-024 | R01 | A | 2.10 | 459.7 | 01A06 | 1 | 1 | 1986-09-12 | 13.58 | CANISTER 01 | SOUND |   |
| T01A-025 | R01 | A | 2.10 | 458.3 | 01A07 | 1 | 1 | 1986-09-12 | 14.05 | CANISTER 01 | SOUND |   |
| T01A-026 | R01 | A | 2.10 | 459.6 | 01A07 | 1 | 1 | 1986-09-12 | 14.05 | CANISTER 01 | SOUND |   |
| T01A-027 | R01 | A | 2.10 | 460.1 | 01A07 | 1 | 1 | 1986-09-12 | 14.05 | CANISTER 01 | SOUND |   |
| T01A-028 | R01 | A | 2.10 | 458.8 | 01A07 | 1 | 1 | 1986-09-12 | 14.05 | CANISTER 01 | SOUND |   |
| T01A-029 | R01 | A | 2.10 | 459.5 | 01A08 | 1 | 1 | 1986-09-12 | 13.26 | CANISTER 01 | SOUND |   |
| T01A-030 | R01 | A | 2.10 | 458.1 | 01A08 | 1 | 1 | 1986-09-12 | 13.26 | CANISTER 01 | SOUND |   |
| T01A-031 | R01 | A | 2.10 | 459.0 | 01A08 | 1 | 1 | 1986-09-12 | 13.26 | CANISTER 01 | SOUND |   |
| T01A-032 | R01 | A | 2.10 | 459.3 | 01A08 | 1 | 1 | 1986-09-12 | 13.26 | CANISTER 01 | SOUND |   |
| T01A-033 | R01 | A | 2.10 | 458.7 | 01A09 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-034 | R01 | A | 2.10 | 458.8 | 01A09 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-035 | R01 | A | 2.10 | 459.3 | 01A09 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-036 | R01 | A | 2.10 | 459.0 | 01A09 | 1 | 1 | 1986-09-12 | 13.30 | CANISTER 01 | SOUND |   |
| T01A-037 | R01 | A | 2.10 | 460.1 | 01A10 | 1 | 1 | 1986-09-12 | 13.29 | CANISTER 01 | SOUND |   |
| T01A-038 | R01 | A | 2.10 | 459.0 | 01A10 | 1 | 1 | 1986-09-12 | 13.29 | CANISTER 01 | SOUND |   |
| T01A-039 | R01 | A | 2.10 | 458.3 | 01A10 | 1 | 1 | 1986-09-12 | 13.29 | CANISTER 02 | SOUND |   |
| T01A-040 | R01 | A | 2.10 | 459.2 | 01A10 | 1 | 1 | 1986-09-12 | 13.29 | CANISTER 02 | SOUND |   |
| T01A-041 | R01 | A | 2.10 | 459.4 | 01A11 | 1 | 1 | 1986-09-12 | 12.61 | CANISTER 02 | SOUND |   |
| T01A-042 | R01 | A | 2.10 | 459.8 | 01A11 | 1 | 1 | 1986-09-12 | 12.61 | CANISTER 02 | SOUND |   |
| T01A-043 | R01 | A | 2.10 | 458.8 | 01A11 | 1 | 1 | 1986-09-12 | 12.61 | CANISTER 02 | SOUND |   |
| T01A-044 | R01 | A | 2.10 | 458.9 | 01A11 | 1 | 1 | 1986-09-12 | 12.61 | CANISTER 02 | SOUND |   |
| T01A-045 | R01 | A | 2.10 | 459.5 | 01A12 | 1 | 1 | 1986-09-12 | 13.09 | CANISTER 02 | SOUND |   |
| T01A-046 | R01 | A | 2.10 | 459.3 | 01A12 | 1 | 1 | 1986-09-12 | 13.09 | CANISTER 02 | SOUND |   |
| T01A-047 | R01 | A | 2.10 | 457.7 | 01A12 | 1 | 1 | 1986-09-12 | 13.09 | CANISTER 02 | SOUND |   |
| T01A-048 | R01 | A | 2.10 | 459.7 | 01A12 | 1 | 1 | 1986-09-12 | 13.09 | CANISTER 02 | SOUND |   |
| T01A-049 | R01 | A | 2.10 | 459.2 | 01A13 | 1 | 1 | 1986-09-12 | 13.23 | CANISTER 02 | SOUND |   |
| T01A-050 | R01 | A | 2.10 | 459.0 | 01A13 | 1 | 1 | 1986-09-12 | 13.23 | CANISTER 02 | SOUND |   |
| T01A-051 | R01 | A | 2.10 | 459.2 | 01A13 | 1 | 1 | 1986-09-12 | 13.23 | CANISTER 02 | SOUND |   |
| T01A-052 | R01 | A | 2.10 | 458.6 | 01A13 | 1 | 1 | 1986-09-12 | 13.23 | CANISTER 02 | SOUND |   |
| T01A-053 | R01 | A | 2.10 | 457.8 | CTR | 1 | 1 | 1986-09-12 | 13.02 | CANISTER 02 | SOUND |   |
| T01B-001 | R01 | A | 2.60 | 458.8 | 01B01 | 2 | 2 | 1988-03-04 | 22.33 | CANISTER 02 | SOUND |   |
| T01B-002 | R01 | A | 2.60 | 458.0 | 01B01 | 2 | 2 | 1988-03-04 | 22.33 | CANISTER 02 | SOUND |   |
| T01B-003 | R01 | A | 2.60 | 459.5 | 01B01 | 2 | 2 | 1988-03-04 | 22.33 | CANISTER 02 | SOUND |   |
| T01B-004 | R01 | A | 2.60 | 459.0 | 01B01 | 2 | 2 | 1988-03-04 | 22.33 | CANISTER 02 | SOUND |   |
| T01B-005 | R01 | A | 2.60 | 458.4 | 01B02 | 2 | 2 | 1988-03-04 | 21.73 | CANISTER 02 | SOUND |   |
| T01B-006 | R01 | A | 2.60 | 459.0 | 01B02 | 2 | 2 | 1988-03-04 | 21.73 | CANISTER 02 | SOUND |   |

… (1,785 more rows in the original file)

## TS1\_cycle\_history\_C18-C29.xlsx

[Open the file](inputs/TS1_cycle_history_C18-C29.xlsx) · Excel workbook, 10 KB

**Sheet: Cycle summary**

| Tolomato Station Unit 1 - operating cycle summary, Cycles 18-29 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rated 2,775 MWt / 886 MWe net. 157 assemblies, 0.4590 MTU each (72.06 MTU core). Compiled by F. Peterson, Reactor Engineering, 6 July 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Start-up | Shutdown | Status | Fresh assemblies loaded | Fresh enrichment (w/o U-235) | Cycle energy (EFPD) | Core average cycle burnup (GWd/MTU) | Boron at shutdown, all rods out (ppm) | Boron worth at shutdown (pcm/ppm) | Power at shutdown (% rated) | Remarks |
| 18 | 2010-04-17 | 2011-10-07 | Completed | 68 | 4.45 | 521 | 20.06 | 12 | -8.01 | 100 |   |
| 19 | 2011-11-12 | 2013-03-15 | Completed | 64 | 4.35 | 475 | 18.29 | 66 | -7.83 | 100 |   |
| 20 | 2013-04-19 | 2014-10-03 | Completed | 68 | 4.4 | 519 | 19.99 | 34 | -7.97 | 100 |   |
| 21 | 2014-11-07 | 2016-03-18 | Completed | 68 | 4.4 | 482 | 18.56 | 62 | -7.91 | 100 |   |
| 22 | 2016-04-21 | 2017-09-09 | Completed | 69 | 4.45 | 495 | 19.06 | 115 | -8.19 | 100 | Shut down 9 Sept 2017 ahead of Hurricane Irma; went straight into the refueling outage. |
| 23 | 2017-10-28 | 2019-03-15 | Completed | 64 | 4.45 | 493 | 18.98 | 91 | -8.14 | 100 |   |
| 24 | 2019-04-18 | 2020-10-02 | Completed | 68 | 4.45 | 515 | 19.83 | 8 | -7.88 | 82 | Outage slid three weeks (outage crew availability). Unit coasted down; figures are at shutdown. |
| 25 | 2020-11-06 | 2022-03-18 | Completed | 64 | 4.5 | 483 | 18.6 | 25 | -8.05 | 100 |   |
| 26 | 2022-04-21 | 2023-10-06 | Completed | 73 | 4.5 | 519 | 19.99 | 76 | -8.14 | 100 |   |
| 27 | 2023-11-08 | 2025-03-14 | Completed | 64 | 4.55 | 481 | 18.52 | 67 | -8.16 | 100 |   |
| 28 | 2025-04-17 | 2026-10-09 | Operating | 72 | 4.5 | 526 | 20.26 | 91 | -8.13 | 100 | In progress. Values are projected to 9 Oct 2026. |
| 29 | 2026-11-13 | 2028-04-07 | Committed | 64 | 4.5 | 490 | 18.87 |   |   | 100 | Fuel delivered or in fabrication. Values are the licensed core design. |

**Sheet: Batch burnups**

| Batch-average burnup by cycle (GWd/MTU). One line per batch in the core. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lead rod = highest rod-average burnup in the batch at shutdown, from the cycle follow calculation. |   |   |   |   |   |   |   |
| Cycle | Batch (region) | Cycle of residence | Assemblies | Initial enrichment (w/o) | Burnup at start-up | Burnup at shutdown | Lead rod at shutdown |
| 18 | R18 | 1 | 68 | 4.45 | 0 | 23.19 | 28.66 |
| 18 | R17 | 2 | 64 | 4.3 | 21.17 | 41.87 | 47.78 |
| 18 | R16 | 3 | 25 | 4.2 | 39.38 | 49.3 | 54.68 |
| 19 | R19 | 1 | 64 | 4.35 | 0 | 21.15 | 25.93 |
| 19 | R18 | 2 | 68 | 4.45 | 23.19 | 42.16 | 48.57 |
| 19 | R17 | 3 | 25 | 4.3 | 41.1 | 50.21 | 56.79 |
| 20 | R20 | 1 | 68 | 4.4 | 0 | 23.03 | 28.29 |
| 20 | R19 | 2 | 64 | 4.35 | 21.15 | 41.83 | 47.6 |
| 20 | R18 | 3 | 25 | 4.45 | 41.22 | 51.15 | 56.17 |
| 21 | R21 | 1 | 68 | 4.4 | 0 | 22.03 | 27.32 |
| 21 | R20 | 2 | 56 | 4.4 | 23 | 42.68 | 48.95 |
| 21 | R19 | 3 | 33 | 4.35 | 41 | 50.51 | 56.16 |
| 22 | R22 | 1 | 69 | 4.45 | 0 | 21.6 | 26.53 |
| 22 | R21 | 2 | 68 | 4.4 | 22.03 | 41.4 | 48.02 |
| 22 | R20 | 3 | 20 | 4.4 | 41.88 | 51.18 | 56.5 |
| 23 | R23 | 1 | 64 | 4.45 | 0 | 21.87 | 27.05 |
| 23 | R22 | 2 | 69 | 4.45 | 21.6 | 41.22 | 46.7 |
| 23 | R21 | 3 | 24 | 4.4 | 40.57 | 50.02 | 56.27 |
| 24 | R24 | 1 | 68 | 4.45 | 0 | 24.52 | 30.24 |
| 24 | R23 | 2 | 44 | 4.45 | 21.93 | 43.93 | 50.56 |
| 24 | R22 | 3 | 45 | 4.45 | 40.65 | 51.28 | 56.77 |
| 25 | R25 | 1 | 64 | 4.5 | 0 | 21.52 | 26.37 |
| 25 | R24 | 2 | 68 | 4.45 | 24.52 | 43.78 | 50.08 |
| 25 | R23 | 3 | 25 | 4.45 | 43.23 | 52.54 | 58.69 |
| 26 | R26 | 1 | 73 | 4.5 | 0 | 23.85 | 29.42 |
| 26 | R25 | 2 | 48 | 4.5 | 21.45 | 42.81 | 49.45 |
| 26 | R24 | 3 | 36 | 4.45 | 43.01 | 53.34 | 58.72 |
| 27 | R27 | 1 | 64 | 4.55 | 0 | 21.92 | 27.14 |
| 27 | R26 | 2 | 61 | 4.5 | 23.83 | 43.49 | 49.53 |
| 27 | R25 | 3 | 32 | 4.5 | 42.39 | 51.95 | 57.87 |
| 28 | R28 | 1 | 72 | 4.5 | 0 | 23.63 | 29.16 |
| 28 | R27 | 2 | 56 | 4.55 | 21.91 | 43.04 | 49.32 |
| 28 | R26 | 3 | 29 | 4.5 | 42.64 | 52.83 | 58.65 |
| 29 | R29 | 1 | 64 | 4.5 | 0 | 21.56 | 26.5 |
| 29 | R28 | 2 | 72 | 4.5 | 23.63 | 42.9 | 49.25 |
| 29 | R27 | 3 | 21 | 4.55 | 42.22 | 51.49 | 57.05 |

**Sheet: Early discharges**

| Assemblies taken out after one cycle |   |   |   |   |
|---|---|---|---|---|
| Outage | Date | Batch | Assemblies | Reason recorded at the time |
| End of C15 | 2007-03-16 | R15 | 8 | Pulled for post-irradiation exam of the last Type B reload; not returned. |
| End of C20 | 2014-10-03 | R20 | 12 | C21 redesign after baffle-side flow review. One failed assembly found by sipping. |
| End of C23 | 2019-03-15 | R23 | 20 | Grid-to-rod fretting concern at peripheral positions. Inspected later; one failure. |
| End of C25 | 2022-03-18 | R25 | 16 | C26 loading pattern changed late to add margin. One grid strap torn in handling. |
| End of C26 | 2023-10-06 | R26 | 12 | Coolant activity showed one leaker in R26. |
| End of C27 | 2025-03-14 | R27 | 8 | C28 pattern change; no fuel concern. |

## TS1\_fuel\_plan\_of\_record\_rev4.xlsx

[Open the file](inputs/TS1_fuel_plan_of_record_rev4.xlsx) · Excel workbook, 7 KB

**Sheet: Reload plan of record**

| Tolomato Unit 1 - fuel plan of record, Cycles 30-40 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev 4, 12 Feb 2026, S. Rogers. Repeats the current 68 / 64 pattern to the end of the license. Not optimized. |   |   |   |   |   |   |   |
| Cycle | Start-up | Shutdown | Fresh assemblies | Enrichment (w/o) | Fresh uranium (MTU) | Fuel due on site | Tails assay assumed (w/o) |
| 30 | 2028-05-12 | 2029-10-05 | 68 | 4.5 | 31.21 | 2028-02-01 | 0.25 |
| 31 | 2029-11-09 | 2031-04-04 | 64 | 4.5 | 29.38 | 2029-08-01 | 0.25 |
| 32 | 2031-05-09 | 2032-10-08 | 68 | 4.5 | 31.21 | 2031-02-01 | 0.25 |
| 33 | 2032-11-12 | 2034-04-07 | 64 | 4.5 | 29.38 | 2032-08-01 | 0.25 |
| 34 | 2034-05-12 | 2035-10-05 | 68 | 4.5 | 31.21 | 2034-02-01 | 0.25 |
| 35 | 2035-11-09 | 2037-04-03 | 64 | 4.5 | 29.38 | 2035-08-01 | 0.25 |
| 36 | 2037-05-08 | 2038-10-08 | 68 | 4.5 | 31.21 | 2037-02-01 | 0.25 |
| 37 | 2038-11-12 | 2040-04-06 | 64 | 4.5 | 29.38 | 2038-08-01 | 0.25 |
| 38 | 2040-05-11 | 2041-10-04 | 68 | 4.5 | 31.21 | 2040-02-01 | 0.25 |
| 39 | 2041-11-08 | 2043-04-03 | 64 | 4.5 | 29.38 | 2041-08-01 | 0.25 |
| 40 | 2043-05-08 | 2044-10-31 | 68 | 4.5 | 31.21 | 2043-02-01 | 0.25 |
| Total |   |   | 728 |   | 334.15 |   |   |

**Sheet: Pool and canisters**

| Spent fuel on site, plan of record |   |   |   |   |
|---|---|---|---|---|
| Pool count after each refueling outage, if no more canisters are loaded. |   |   |   |   |
| Outage | Date complete | Assemblies in pool | Canisters loaded to date | Note |
| End of C27 | 2025-04-17 | 1021 | 18 | Actual |
| End of C28 | 2026-11-13 | 1085 | 18 | C29 reload in |
| End of C29 | 2028-05-12 | 1153 | 18 | C30 reload in |
| End of C30 | 2029-11-09 | 1217 | 18 | C31 reload in |
| End of C31 | 2031-05-09 | 1285 | 18 | C32 reload in |
| End of C32 | 2032-11-12 | 1349 | 18 | C33 reload in |
| End of C33 | 2034-05-12 | 1417 | 18 | C34 reload in |
| End of C34 | 2035-11-09 | 1481 | 18 | C35 reload in |
| End of C35 | 2037-05-08 | 1549 | 18 | C36 reload in |
| End of C36 | 2038-11-12 | 1613 | 18 | C37 reload in |
| End of C37 | 2040-05-11 | 1681 | 18 | C38 reload in |
| End of C38 | 2041-11-08 | 1745 | 18 | C39 reload in |
| End of C39 | 2043-05-08 | 1813 | 18 | C40 reload in |
| End of C40 | 2044-10-31 | 1970 | 18 | Last core moved to pool |
| Canisters still to load, all years (37 each) |   | 54 |   |   |
| Next loading campaign is budgeted for winter 2030-31. Quantity not yet set. (B. Griffin) |   |   |   |   |

## TS1\_fuel\_storage\_limits\_extract.pdf

[Open the file](inputs/TS1_fuel_storage_limits_extract.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TS1 working extract, June 30, 2026. Information only.
Page 1
Tolomato Station Unit 1
Fuel and fuel storage limits: working extract
Prepared by B. Griffin, Dry Storage Program Manager, from Technical Specifications through Amendment 231 and
Certificate of Compliance 72-1193, Amendment 4. Extracted June 30, 2026. The controlled documents govern.
A. Technical Specifications
Section
Text (extracted)
4.2.1
The reactor shall contain 157 fuel assemblies. The peak rod average burnup shall not exceed 62
GWd/MTU.
4.3.1.1.a
The spent fuel storage racks are designed and shall be maintained with fuel assemblies having a
maximum U-235 enrichment of 5.0 weight percent.
4.3.1.2.a
The new fuel storage racks are designed and shall be maintained with fuel assemblies having a
maximum U-235 enrichment of 5.0 weight percent.
4.3.3
The spent fuel storage pool is designed and shall be maintained with a storage capacity limited to
no more than 1,428 fuel assemblies.
Eight pool cells are blocked by in-pool equipment and are out of use. Station policy (NGP-14) is to
keep room in the pool for one full core, 157 assemblies, at all times while the unit is licensed to operate.
B. Storage system: Seminole SC-37 canister
Eighteen canisters are loaded (666 assemblies). Each canister holds 37 PWR assemblies. Limits for the
contents:
Parameter
Limit
Initial enrichment
5.0 w/o U-235 maximum
Assembly average burnup
60 GWd/MTU maximum
Decay heat, any one assembly
0.90 kW
Decay heat, canister total
33.3 kW
Cooling time
3 years minimum, and longer if needed to meet the heat limits
Failed or damaged fuel
In a damaged fuel can, outer cells only. Up to 12 per canister.

--- page 2 of 2 ---
TS1 working extract, June 30, 2026. Information only.
Page 2
C. Decay heat for Type C fuel, watts per MTU
Assembly average burnup across the top, years since discharge down the side. Interpolate. Multiply by
0.459 MTU for one assembly.
Years
25 GWd
30 GWd
35 GWd
40 GWd
45 GWd
50 GWd
55 GWd
60 GWd
3
1,080
1,380
1,700
2,050
2,450
2,880
3,350
3,880
4
940
1,180
1,450
1,750
2,080
2,440
2,840
3,290
5
840
1,060
1,290
1,550
1,840
2,150
2,500
2,890
6
780
970
1,180
1,420
1,670
1,950
2,260
2,610
7
730
910
1,110
1,320
1,550
1,810
2,090
2,410
8
700
870
1,050
1,240
1,460
1,700
1,960
2,260
10
650
800
970
1,140
1,330
1,550
1,780
2,040
12
620
760
910
1,070
1,250
1,440
1,660
1,900
15
580
710
840
990
1,150
1,330
1,520
1,740
20
530
640
760
890
1,030
1,190
1,360
1,550
25
480
580
690
810
940
1,080
1,230
1,390
30
440
530
630
740
850
980
1,110
1,260
```

## West\_RE\_waste\_numbers\_2026-07-10.eml

[Open the file](inputs/West_RE_waste_numbers_2026-07-10.eml) · email, 2 KB

```
From: Bobby West <bwest@tolomatostation.org>
To: Susan Brooks <sbrooks@calusafuel.coop>
Cc: Folake Peterson <fpeterson@tolomatostation.org>, Brenda Griffin <bgriffin@tolomatostation.org>
Date: Fri, 10 Jul 2026 14:22:07 -0400
Subject: RE: Waste numbers for the Board strategy

Susan,

The shipping log is in the project folder as you asked, 2013 through 2025. Volumes
are what went in the ground, after compaction. RF21 means the refueling outage at the
end of Cycle 21, and so on. OPS is everything that did not come from an outage.

You will have gathered I am on the side of the 24-month people. My numbers say an
outage makes about 4,000 cubic feet of waste. Skip two of them and that is 8,000
cubic feet that never exists, and my crew picks up that much less dose. Nobody
ever counts that when the talk is all spent fuel. Volume is volume.

Folake and I also went through the pool list with a highlighter. We make it 64
Type C assemblies in the pool that ran only one cycle. They were expensive and
they are just sitting there. I would love to see all 64 go back in before we buy
another new one.

Holler if the log does not make sense.

Bobby

Bobby West
Radwaste and Shipping Supervisor
Tolomato Station

> On Jul 9, 2026, Susan Brooks wrote:
> Bobby, could you send the low-level waste shipping log back to about 2013, and
> tell me anything you think we will miss? We are putting together the refueling
> strategy Andrea wants for the August Board.
```
