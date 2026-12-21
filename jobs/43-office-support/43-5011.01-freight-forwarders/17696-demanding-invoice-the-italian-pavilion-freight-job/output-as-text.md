# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Billing\_workbook\_HXI-26-0417.xlsx

[Open the file](output/Billing_workbook_HXI-26-0417.xlsx) · Excel workbook, 93 KB

**Sheet: Guide**

| Billing workbook, job HXI-26-0417, CITDO / BCM Americas 2026 |   |   |
|---|---|---|
| Blue figures are entered from source documents. Black figures are formulas. |   |   |
| Sheet | What it holds |   |
| Register | 22 invoices: number, dates, customer, total, deposit, balance |   |
| Invoice lines | Every printed line, with live quantity, rate and amount, and its source |   |
| By charge type | Same totals by type of charge, for posting |   |
| Rates | All rates and terms, with source |   |
| Customers | Customer master and Schedule A status |   |
| Tally | Crate volumes and weights from Genoa |   |
| RT and contribution | RT per house bill, inbound freight, division of the 15,000.00 |   |
| Material handling | Receiving and load-out reports rated line by line |   |
| Work tickets | 21 tickets: hours and charge |   |
| Container 2 costs | Day-by-day split of demurrage and exam costs; time limits on all three TAL invoices |   |
| Return | Midway charges recomputed |   |
| Deposits | 16 receipts and where each is applied |   |
| Carried by Halsted | What we do not bill, and why |   |
| Ledger check | Treatment of all 68 cost lines, and corrections to post |   |
| Checks | 20 tie-outs |   |
| Where the billing differs from the billing notes of 13 November |   |   |
| Billing note | What is billed | Why |
| Peak season surcharge: spread 2,700.00 | Not billed | Clause 9: 30 days' notice. Given 10 Sept, after the cargo was received |
| Container 2: all demurrage and exam costs to Varaldo | Varaldo pays what its crate caused. The random exam (2 to 5 Oct demurrage, devan) is shared by the six in the box. 6, 7 and 15 Oct are ours | Clause 5; broker and carrier mail. Demurrage is billed separately, by 21 Nov |
| Containers 1 and 3: split by RT | Not billed | C1: our 30-day limit passed on 15 Nov. C3: TAL invoiced too late. CITDO, not the shippers, asked for both holds |
| Container 2: 25% Saturday overtime | Not billed | Service rates: only for scheduling beyond our control |
| Casalgrande: asks for 14.2 m3 | 19.190 RT | Clause 3: RT are taken from the Genoa tally. The return measured 19.190 m3 too |
| Vetrella: no contribution | As noted | Schedule A: Guest |
| For posting |   |   |
| Revenue account codes are not in the job folder. Lines carry the ledger's cost codes so revenue can be matched to cost. |   |   |
| CR-90523 (Alimec Holding, 8,500.00) splits: 4,000.00 Dolcemec, 4,500.00 Fredda Linea. CR-90532 and CR-90556 are both Modulpan. |   |   |
| Reverse ledger line 36 (accrual 4,400.00) and line 43 (void ticket 48229, 678.60). |   |   |
| Tickets 48224, 48237 and 48245 are billed but have no cost transfer in the ledger. |   |   |
| "Cents placed" on Invoice lines marks the four contribution shares that are one cent below quantity x rate, so that the 14 shares total 15,000.00. |   |   |

**Sheet: Register**

| Invoice register, job HXI-26-0417 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Demurrage invoices go out on 20 November; the rest post in the 30 November run. Balances are live from Invoice lines and Deposits. |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice no. | Invoice date | Due date | Account | Customer | House bill | Type | Container(s) | Total charges USD | Deposit credited USD | Balance due USD | Deposit receipt(s) | Invoice email |
| HXI-118406 | 2026-11-20 | 2026-12-20 | IT44017 | Casalgrande Forni S.p.A. | HXIG-2609-02 | Demurrage | TRLU8062937 | 403.94 | 0 | 403.94 |   | amministrazione@casalgrandeforni.example |
| HXI-118407 | 2026-11-20 | 2026-12-20 | IT44038 | Incarto Rapido S.r.l. | HXIG-2609-05 | Demurrage | TRLU8062937 | 177.76 | 0 | 177.76 |   | contabilita@incartorapido.example |
| HXI-118408 | 2026-11-20 | 2026-12-20 | IT44052 | Modulpan S.p.A. | HXIG-2609-07 | Demurrage | TRLU8062937 | 151.7 | 0 | 151.7 |   | contabilita@modulpan.example |
| HXI-118409 | 2026-11-20 | 2026-12-20 | IT44059 | Nastri Tre Torri S.r.l. | HXIG-2609-08 | Demurrage | TRLU8062937 | 145.94 | 0 | 145.94 |   | amministrazione@nastritretorri.example |
| HXI-118410 | 2026-11-20 | 2026-12-20 | IT44066 | Pesatura Adige S.r.l. | HXIG-2609-09 | Demurrage | TRLU8062937 | 77.74 | 0 | 77.74 |   | contabilita@pesaturaadige.example |
| HXI-118411 | 2026-11-20 | 2026-12-20 | IT44101 | Officine Varaldo S.p.A. | HXIG-2609-14 | Demurrage | TRLU8062937 | 4662.92 | 0 | 4662.92 |   | amministrazione@officinevaraldo.example |
| HXI-118412 | 2026-11-30 | 2026-12-30 | IT44010 | Barbolini Impianti S.r.l. | HXIG-2609-01 | Main | TRLU8044173 | 19146 | 6000 | 13146 | CR-90514 | contabilita@barbolini-impianti.example |
| HXI-118413 | 2026-11-30 | 2026-12-30 | IT44017 | Casalgrande Forni S.p.A. | HXIG-2609-02 | Main | TRLU8062937 | 28083.9 | 7000 | 21083.9 | CR-90520 | amministrazione@casalgrandeforni.example |
| HXI-118414 | 2026-11-30 | 2026-12-30 | IT44024 | Dolcemec S.r.l. | HXIG-2609-03 | Main | TRLU8044173 | 11720.5 | 4000 | 7720.48 | CR-90523 | contabilita@dolcemec.example |
| HXI-118415 | 2026-11-30 | 2026-12-30 | IT44031 | Fredda Linea S.r.l. | HXIG-2609-04 | Main | TRLU8044173 | 9338.1 | 4500 | 4838.1 | CR-90523 | amministrazione@freddalinea.example |
| HXI-118416 | 2026-11-30 | 2026-12-30 | IT44038 | Incarto Rapido S.r.l. | HXIG-2609-05 | Main | TRLU8062937 | 9520.51 | 3000 | 6520.51 | CR-90526 | contabilita@incartorapido.example |
| HXI-118417 | 2026-11-30 | 2026-12-30 | IT44045 | Lamberti &amp; Zorzi S.n.c. | HXIG-2609-06 | Main | TRLU8044173 | 2712.62 | 1200 | 1512.62 | CR-90529 | amministrazione@lambertizorzi.example |
| HXI-118418 | 2026-11-30 | 2026-12-30 | IT44052 | Modulpan S.p.A. | HXIG-2609-07 | Main | TRLU8044173, TRLU8062937 | 21757.6 | 6500 | 15257.6 | CR-90532, CR-90556 | contabilita@modulpan.example |
| HXI-118419 | 2026-11-30 | 2026-12-30 | IT44059 | Nastri Tre Torri S.r.l. | HXIG-2609-08 | Main | TRLU8062937 | 5354.09 | 2200 | 3154.09 | CR-90535 | amministrazione@nastritretorri.example |
| HXI-118420 | 2026-11-30 | 2026-12-30 | IT44066 | Pesatura Adige S.r.l. | HXIG-2609-09 | Main | TRLU8062937 | 3123.2 | 1500 | 1623.2 | CR-90538 | contabilita@pesaturaadige.example |
| HXI-118421 | 2026-11-30 | 2026-12-30 | IT44073 | Raffinatrici Piemonte S.r.l. | HXIG-2609-10 | Main | TRLU8045523 | 19891.1 | 8000 | 11891.1 | CR-90541 | amministrazione@raffinatricipiemonte.example |
| HXI-118422 | 2026-11-30 | 2026-12-30 | IT44080 | Stampi Orobici S.r.l. | HXIG-2609-11 | Main | TRLU8044173 | 6337.85 | 2000 | 4337.85 | CR-90544 | contabilita@stampiorobici.example |
| HXI-118423 | 2026-11-30 | 2026-12-30 | IT44087 | Tecnoglassa S.r.l. | HXIG-2609-12 | Main | TRLU8045523 | 13161.2 | 4000 | 9161.19 | CR-90547 | amministrazione@tecnoglassa.example |
| HXI-118424 | 2026-11-30 | 2026-12-30 | IT44094 | Umidor Celle S.r.l. | HXIG-2609-13 | Main | TRLU8045523 | 6143.03 | 2500 | 3643.03 | CR-90550 | contabilita@umidorcelle.example |
| HXI-118425 | 2026-11-30 | 2026-12-30 | IT44101 | Officine Varaldo S.p.A. | HXIG-2609-14 | Main | TRLU8062937 | 20617.3 | 6000 | 14617.3 | CR-90553 | amministrazione@officinevaraldo.example |
| HXI-118426 | 2026-11-30 | 2026-12-30 | IT44108 | Vetrella Automazione S.r.l. | HXIG-2609-15 | Main | TRLU8045523 | 13705.2 | 4475 | 9230.2 | CR-90559 | contabilita@vetrella-automazione.example |
| HXI-118427 | 2026-11-30 | 2026-12-30 | IT44115 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | HXIG-2609-16 | Main | TRLU8045523 | 31629.5 | 5000 | 26629.5 | CR-90517 | amministrazione@citdo.example |
| Total |   |   |   |   |   |   |   | 227862 | 67875 | 159987 |   |   |
| Demurrage invoices, 20 Nov |   |   |   |   |   |   |   | 5620 | 0 | 5620 |   |   |
| Main invoices, 30 Nov |   |   |   |   |   |   |   | 222242 | 67875 | 154367 |   |   |

**Sheet: Invoice lines**

| Invoice lines: every line on every invoice |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantity, rate and amount are live formulas back to the calculation sheets. Ledger code is the code used on the cost side of the job ledger; FEE has no cost line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice no. | Account | House bill | Customer | Line | Charge type | Ledger code | Description | Basis, as printed | Quantity | Unit | Rate USD | Amount USD | Source; calculation sheet | Cents placed |
| HXI-118406 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 1 | Demurrage | DEM | Demurrage at Newark, 2 to 5 October 2026, shared | Government exam hold on the whole container. 4 days x 310.00 = 1,240.00, shared by RT loaded in it: 19.190 of 58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT. | 19.19 | RT | 21.0494 | 403.94 | TAL-D-771903; Container 2 costs A, C | 0 |
| HXI-118407 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 1 | Demurrage | DEM | Demurrage at Newark, 2 to 5 October 2026, shared | Government exam hold on the whole container. 4 days x 310.00 = 1,240.00, shared by RT loaded in it: 8.445 of 58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT. | 8.445 | RT | 21.0494 | 177.76 | TAL-D-771903; Container 2 costs A, C | 0 |
| HXI-118408 | IT44052 | HXIG-2609-07 | Modulpan S.p.A. | 1 | Demurrage | DEM | Demurrage at Newark, 2 to 5 October 2026, shared | Government exam hold on the whole container. 4 days x 310.00 = 1,240.00, shared by RT loaded in it: 7.207 of 58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT. | 7.207 | RT | 21.0494 | 151.7 | TAL-D-771903; Container 2 costs A, C | 0 |
| HXI-118409 | IT44059 | HXIG-2609-08 | Nastri Tre Torri S.r.l. | 1 | Demurrage | DEM | Demurrage at Newark, 2 to 5 October 2026, shared | Government exam hold on the whole container. 4 days x 310.00 = 1,240.00, shared by RT loaded in it: 6.933 of 58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT. | 6.933 | RT | 21.0494 | 145.94 | TAL-D-771903; Container 2 costs A, C | 0 |
| HXI-118410 | IT44066 | HXIG-2609-09 | Pesatura Adige S.r.l. | 1 | Demurrage | DEM | Demurrage at Newark, 2 to 5 October 2026, shared | Government exam hold on the whole container. 4 days x 310.00 = 1,240.00, shared by RT loaded in it: 3.693 of 58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT. | 3.693 | RT | 21.0494 | 77.74 | TAL-D-771903; Container 2 costs A, C | 0 |
| HXI-118411 | IT44101 | HXIG-2609-14 | Officine Varaldo S.p.A. | 1 | Demurrage | DEM | Demurrage at Newark, 2 to 5 October 2026, shared | Government exam hold on the whole container. 4 days x 310.00 = 1,240.00, shared by RT loaded in it: 13.441 of 58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT. | 13.441 | RT | 21.0494 | 282.92 | TAL-D-771903; Container 2 costs A, C | 0 |
| HXI-118411 | IT44101 | HXIG-2609-14 | Officine Varaldo S.p.A. | 2 | Demurrage | DEM | Demurrage at Newark, 8 and 9 October 2026 | Container held for crate VAR-03 (no IPPC mark), waiting for shipper's instructions. Chargeable days 7 and 8, Tirreno Atlantic Line rate. | 2 | days | 465 | 930 | TAL-D-771903; Container 2 costs A | 0 |
| HXI-118411 | IT44101 | HXIG-2609-14 | Officine Varaldo S.p.A. | 3 | Demurrage | DEM | Demurrage at Newark, 10 to 14 October 2026 | VAR-03: instructions received 12 October, re-crated 12 October, wood destroyed and container released 13 October, available for pickup 14 October. Chargeable days 9 to 13, Tirreno Atlantic Line rate. | 5 | days | 690 | 3450 | TAL-D-771903; Container 2 costs A | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 1 | Inbound freight | OFR | Inbound freight, Genoa CFS to show dock | Genoa CFS tally, 2 Sep: BAR-01 to 04: 8.968 + 4.921 + 3.400 + 1.560 = 18.849 m3. Weight 3.620 t is lower, so 1 m3 = 1 RT. Agreement clause 3. | 18.849 | RT | 245 | 4618.01 | CFS tally; Tally, RT and contribution | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 2 | CITDO contribution | OFR | Less: part paid by CITDO | Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced by 15,000.00 / 18,650.63 to stay within CITDO's limit = 197.0443 per RT. | 6 | RT | -197.044 | -1182.27 | Agreement clause 8; RT and contribution | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 3 | US customs entry | ENT | US customs entry | One inbound house bill, HXIG-2609-01. Agreement clause 4. | 1 | bill | 165 | 165 | Agreement clause 4 | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 4 | Material handling | DOK | Material handling, crated or skidded (CR) | Receipt DR-7141, Tue 13 Oct, 4 pieces: scale 7,980 lb, rounded up to the next 100 lb (1 cwt). | 80 | cwt | 112 | 8960 | DR-7141; Material handling A | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 5 | Outbound overtime | DOK | Overtime surcharge, load-out (CR) | Load-out LO-3311, Sat 24 Oct, 10:15; Saturday is overtime. Scale 5,895 lb, rounded up. 25% x 112.00 per cwt. | 59 | cwt | 28 | 1652 | LO-3311; Material handling B | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 6 | Forklift and rigging | LAB | Rigging crew, straight time | Ticket 48207, Wed 14 Oct, 09:00 to 12:00. | 3 | hours | 585 | 1755 | WT 48207; Work tickets | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 7 | Forklift and rigging | LAB | Forklift 5,000 lb, double time | Ticket 48224, Sun 18 Oct, 10:00 to 12:00. Sunday. | 2 | hours | 472 | 944 | WT 48224; Work tickets | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 8 | Return freight | RET | Return ocean freight, Chicago to Genoa | Midway Consolidators MCL-26-9083, at cost. House bill HXIG-2610R-01: 15.449 m3. Clause 6. | 15.449 | W/M | 118 | 1822.98 | MCL-26-9083; Return | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 9 | Return freight | RET | Return CFS handling | As above. | 15.449 | W/M | 14 | 216.29 | MCL-26-9083; Return | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 10 | Return freight | RET | Return documentation | As above, per house bill. | 1 | bill | 45 | 45 | MCL-26-9083; Return | 0 |
| HXI-118412 | IT44010 | HXIG-2609-01 | Barbolini Impianti S.r.l. | 11 | Forwarding fee | FEE | Halsted forwarding fee, return | One return house bill, HXIG-2610R-01. Clause 6. | 1 | bill | 150 | 150 | Agreement clause 6; Return | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 1 | Inbound freight | OFR | Inbound freight, Genoa CFS to show dock | Genoa CFS tally, 4 Sep: CAS-01 to 04: 8.546 + 6.723 + 2.429 + 1.492 = 19.190 m3. Weight 5.000 t is lower, so 1 m3 = 1 RT. Agreement clause 3. | 19.19 | RT | 245 | 4701.55 | CFS tally; Tally, RT and contribution | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 2 | CITDO contribution | OFR | Less: part paid by CITDO | Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced by 15,000.00 / 18,650.63 to stay within CITDO's limit = 197.0443 per RT. | 6 | RT | -197.044 | -1182.27 | Agreement clause 8; RT and contribution | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 3 | US customs entry | ENT | US customs entry | One inbound house bill, HXIG-2609-02. Agreement clause 4. | 1 | bill | 165 | 165 | Agreement clause 4 | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 4 | Material handling | DOK | Material handling, crated or skidded (CR) | Receipt DR-7154, Sat 17 Oct, 4 pieces: 5,000 kg x 2.20462 = 11,023.1 lb (no scale that day), rounded up to the next 100 lb (1 cwt). | 111 | cwt | 112 | 12432 | DR-7154; Material handling A | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 5 | Outbound overtime | DOK | Overtime surcharge, load-out (CR) | Load-out LO-3312, Sat 24 Oct, 13:30; Saturday is overtime. Scale 10,860 lb, rounded up. 25% x 112.00 per cwt. | 109 | cwt | 28 | 3052 | LO-3312; Material handling B | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 6 | Forklift and rigging | LAB | Rigging crew, straight time | Ticket 48226, Mon 19 Oct, 08:00 to 12:30. | 4.5 | hours | 585 | 2632.5 | WT 48226; Work tickets | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 7 | Forklift and rigging | LAB | Rigging crew, overtime | Ticket 48239, Sat 24 Oct, 09:00 to 12:30. Saturday. | 3.5 | hours | 877.5 | 3071.25 | WT 48239; Work tickets | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 8 | Government exam | EXM | Customs exam at Newark, share of unloading and reloading | US Customs random exam of the whole container, 5 October. Newark Bay Exam Services NBX-20931, at cost: 1,485.00, shared by RT loaded in it: 19.190 of 58.909 RT. 1,485.00 / 58.909 = 25.2084 per RT. Agreement clause 5. | 19.19 | RT | 25.2084 | 483.75 | NBX-20931; Container 2 costs B, C | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 9 | Return freight | RET | Return ocean freight, Chicago to Genoa | Midway Consolidators MCL-26-9083, at cost. House bill HXIG-2610R-02: 19.190 m3. Clause 6. | 19.19 | W/M | 118 | 2264.42 | MCL-26-9083; Return | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 10 | Return freight | RET | Return CFS handling | As above. | 19.19 | W/M | 14 | 268.66 | MCL-26-9083; Return | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 11 | Return freight | RET | Return documentation | As above, per house bill. | 1 | bill | 45 | 45 | MCL-26-9083; Return | 0 |
| HXI-118413 | IT44017 | HXIG-2609-02 | Casalgrande Forni S.p.A. | 12 | Forwarding fee | FEE | Halsted forwarding fee, return | One return house bill, HXIG-2610R-02. Clause 6. | 1 | bill | 150 | 150 | Agreement clause 6; Return | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 1 | Inbound freight | OFR | Inbound freight, Genoa CFS to show dock | Genoa CFS tally, 2 Sep: DOL-01 to 03: 5.292 + 2.834 + 1.500 = 9.626 m3. Weight 2.690 t is lower, so 1 m3 = 1 RT. Agreement clause 3. | 9.626 | RT | 245 | 2358.37 | CFS tally; Tally, RT and contribution | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 2 | CITDO contribution | OFR | Less: part paid by CITDO | Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced by 15,000.00 / 18,650.63 to stay within CITDO's limit = 197.0443 per RT. | 6 | RT | -197.044 | -1182.27 | Agreement clause 8; RT and contribution | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 3 | US customs entry | ENT | US customs entry | One inbound house bill, HXIG-2609-03. Agreement clause 4. | 1 | bill | 165 | 165 | Agreement clause 4 | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 4 | Material handling | DOK | Material handling, crated or skidded (CR) | Receipt DR-7142, Tue 13 Oct, 3 pieces: scale 5,950 lb, rounded up to the next 100 lb (1 cwt). | 60 | cwt | 112 | 6720 | DR-7142; Material handling A | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 5 | Forklift and rigging | LAB | Rigging crew, straight time | Ticket 48213, Wed 14 Oct, 15:00 to 18:00. 15:00 to 16:30 at the straight-time rate. | 1.5 | hours | 585 | 877.5 | WT 48213; Work tickets | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 6 | Forklift and rigging | LAB | Rigging crew, overtime | Ticket 48213, Wed 14 Oct, 15:00 to 18:00. 16:30 to 18:00 at the overtime rate. | 1.5 | hours | 877.5 | 1316.25 | WT 48213; Work tickets | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 7 | Return freight | RET | Return ocean freight, Chicago to Genoa | Midway Consolidators MCL-26-9083, at cost. House bill HXIG-2610R-03: 9.626 m3. Clause 6. | 9.626 | W/M | 118 | 1135.87 | MCL-26-9083; Return | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 8 | Return freight | RET | Return CFS handling | As above. | 9.626 | W/M | 14 | 134.76 | MCL-26-9083; Return | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 9 | Return freight | RET | Return documentation | As above, per house bill. | 1 | bill | 45 | 45 | MCL-26-9083; Return | 0 |
| HXI-118414 | IT44024 | HXIG-2609-03 | Dolcemec S.r.l. | 10 | Forwarding fee | FEE | Halsted forwarding fee, return | One return house bill, HXIG-2610R-03. Clause 6. | 1 | bill | 150 | 150 | Agreement clause 6; Return | 0 |
| HXI-118415 | IT44031 | HXIG-2609-04 | Fredda Linea S.r.l. | 1 | Inbound freight | OFR | Inbound freight, Genoa CFS to show dock | Genoa CFS tally, 2 Sep: FRE-01 to 03: 8.724 + 2.233 + 1.020 = 11.977 m3. Weight 2.775 t is lower, so 1 m3 = 1 RT. Agreement clause 3. | 11.977 | RT | 245 | 2934.37 | CFS tally; Tally, RT and contribution | 0 |
| HXI-118415 | IT44031 | HXIG-2609-04 | Fredda Linea S.r.l. | 2 | CITDO contribution | OFR | Less: part paid by CITDO | Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced by 15,000.00 / 18,650.63 to stay within CITDO's limit = 197.0443 per RT. | 6 | RT | -197.044 | -1182.27 | Agreement clause 8; RT and contribution | 0 |
| HXI-118415 | IT44031 | HXIG-2609-04 | Fredda Linea S.r.l. | 3 | US customs entry | ENT | US customs entry | One inbound house bill, HXIG-2609-04. Agreement clause 4. | 1 | bill | 165 | 165 | Agreement clause 4 | 0 |
| HXI-118415 | IT44031 | HXIG-2609-04 | Fredda Linea S.r.l. | 4 | Material handling | DOK | Material handling, crated or skidded (CR) | Receipt DR-7143, Tue 13 Oct, 3 pieces: scale 6,155 lb, rounded up to the next 100 lb (1 cwt). | 62 | cwt | 112 | 6944 | DR-7143; Material handling A | 0 |
| HXI-118415 | IT44031 | HXIG-2609-04 | Fredda Linea S.r.l. | 5 | Forklift and rigging | LAB | Forklift 15,000 lb, straight time | Ticket 48212, Wed 14 Oct, 13:00 to 14:30. | 1.5 | hours | 318 | 477 | WT 48212; Work tickets | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 1 | Inbound freight | OFR | Inbound freight, Genoa CFS to show dock | Genoa CFS tally, 4 Sep: INC-01 to 03: 6.138 + 1.558 + 0.749 = 8.445 m3. Weight 2.041 t is lower, so 1 m3 = 1 RT. Agreement clause 3. | 8.445 | RT | 245 | 2069.03 | CFS tally; Tally, RT and contribution | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 2 | CITDO contribution | OFR | Less: part paid by CITDO | Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced by 15,000.00 / 18,650.63 to stay within CITDO's limit = 197.0443 per RT. | 6 | RT | -197.044 | -1182.27 | Agreement clause 8; RT and contribution | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 3 | US customs entry | ENT | US customs entry | One inbound house bill, HXIG-2609-05. Agreement clause 4. | 1 | bill | 165 | 165 | Agreement clause 4 | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 4 | Material handling | DOK | Material handling, crated or skidded (CR) | Receipt DR-7155, Sat 17 Oct, 3 pieces: 2,041 kg x 2.20462 = 4,499.6 lb (no scale that day), rounded up to the next 100 lb (1 cwt). | 45 | cwt | 112 | 5040 | DR-7155; Material handling A | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 5 | Outbound overtime | DOK | Overtime surcharge, load-out (CR) | Load-out LO-3314, Fri 23 Oct, 18:40; after 16:30 is overtime. Scale 3,920 lb, rounded up. 25% x 112.00 per cwt. | 40 | cwt | 28 | 1120 | LO-3314; Material handling B | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 6 | Forklift and rigging | LAB | Forklift 5,000 lb, straight time | Ticket 48227, Mon 19 Oct, 08:30 to 10:00. | 1.5 | hours | 236 | 354 | WT 48227; Work tickets | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 7 | Forklift and rigging | LAB | Forklift 5,000 lb, overtime | Ticket 48237, Fri 23 Oct, 17:00 to 18:30. After 16:30. | 1.5 | hours | 354 | 531 | WT 48237; Work tickets | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 8 | Government exam | EXM | Customs exam at Newark, share of unloading and reloading | US Customs random exam of the whole container, 5 October. Newark Bay Exam Services NBX-20931, at cost: 1,485.00, shared by RT loaded in it: 8.445 of 58.909 RT. 1,485.00 / 58.909 = 25.2084 per RT. Agreement clause 5. | 8.445 | RT | 25.2084 | 212.88 | NBX-20931; Container 2 costs B, C | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 9 | Return freight | RET | Return ocean freight, Chicago to Genoa | Midway Consolidators MCL-26-9083, at cost. House bill HXIG-2610R-05: 7.696 m3. Clause 6. | 7.696 | W/M | 118 | 908.13 | MCL-26-9083; Return | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 10 | Return freight | RET | Return CFS handling | As above. | 7.696 | W/M | 14 | 107.74 | MCL-26-9083; Return | 0 |
| HXI-118416 | IT44038 | HXIG-2609-05 | Incarto Rapido S.r.l. | 11 | Return freight | RET | Return documentation | As above, per house bill. | 1 | bill | 45 | 45 | MCL-26-9083; Return | 0 |

… (92 more rows in the original file)

**Sheet: By charge type**

| Charges by invoice and type |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Invoice no. | Customer | Inbound freight | CITDO contribution | US customs entry | Material handling | Outbound overtime | Forklift and rigging | Demurrage | Government exam | Emergency Action Notification | Return freight | Forwarding fee | Total USD |
| HXI-118406 | Casalgrande Forni S.p.A. | 0 | 0 | 0 | 0 | 0 | 0 | 403.94 | 0 | 0 | 0 | 0 | 403.94 |
| HXI-118407 | Incarto Rapido S.r.l. | 0 | 0 | 0 | 0 | 0 | 0 | 177.76 | 0 | 0 | 0 | 0 | 177.76 |
| HXI-118408 | Modulpan S.p.A. | 0 | 0 | 0 | 0 | 0 | 0 | 151.7 | 0 | 0 | 0 | 0 | 151.7 |
| HXI-118409 | Nastri Tre Torri S.r.l. | 0 | 0 | 0 | 0 | 0 | 0 | 145.94 | 0 | 0 | 0 | 0 | 145.94 |
| HXI-118410 | Pesatura Adige S.r.l. | 0 | 0 | 0 | 0 | 0 | 0 | 77.74 | 0 | 0 | 0 | 0 | 77.74 |
| HXI-118411 | Officine Varaldo S.p.A. | 0 | 0 | 0 | 0 | 0 | 0 | 4662.92 | 0 | 0 | 0 | 0 | 4662.92 |
| HXI-118412 | Barbolini Impianti S.r.l. | 4618.01 | -1182.27 | 165 | 8960 | 1652 | 2699 | 0 | 0 | 0 | 2084.27 | 150 | 19146 |
| HXI-118413 | Casalgrande Forni S.p.A. | 4701.55 | -1182.27 | 165 | 12432 | 3052 | 5703.75 | 0 | 483.75 | 0 | 2578.08 | 150 | 28083.9 |
| HXI-118414 | Dolcemec S.r.l. | 2358.37 | -1182.27 | 165 | 6720 | 0 | 2193.75 | 0 | 0 | 0 | 1315.63 | 150 | 11720.5 |
| HXI-118415 | Fredda Linea S.r.l. | 2934.37 | -1182.27 | 165 | 6944 | 0 | 477 | 0 | 0 | 0 | 0 | 0 | 9338.1 |
| HXI-118416 | Incarto Rapido S.r.l. | 2069.03 | -1182.27 | 165 | 5040 | 1120 | 885 | 0 | 212.88 | 0 | 1060.87 | 150 | 9520.51 |
| HXI-118417 | Lamberti &amp; Zorzi S.n.c. | 999.36 | -803.74 | 165 | 2352 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2712.62 |
| HXI-118418 | Modulpan S.p.A. | 4709.39 | -1182.27 | 165 | 13104 | 0 | 2047.5 | 0 | 181.68 | 0 | 2582.31 | 150 | 21757.6 |
| HXI-118419 | Nastri Tre Torri S.r.l. | 1698.59 | -1182.27 | 165 | 4144 | 0 | 354 | 0 | 174.77 | 0 | 0 | 0 | 5354.09 |
| HXI-118420 | Pesatura Adige S.r.l. | 904.79 | -727.68 | 165 | 2688 | 0 | 0 | 0 | 93.09 | 0 | 0 | 0 | 3123.2 |
| HXI-118421 | Raffinatrici Piemonte S.r.l. | 1683.15 | -1182.27 | 165 | 17024 | 0 | 1113 | 0 | 0 | 0 | 938.25 | 150 | 19891.1 |
| HXI-118422 | Stampi Orobici S.r.l. | 576.49 | -463.64 | 165 | 5824 | 0 | 236 | 0 | 0 | 0 | 0 | 0 | 6337.85 |
| HXI-118423 | Tecnoglassa S.r.l. | 2489.94 | -1182.26 | 165 | 6272 | 1540 | 2340 | 0 | 0 | 0 | 1386.51 | 150 | 13161.2 |
| HXI-118424 | Umidor Celle S.r.l. | 1872.29 | -1182.26 | 165 | 4816 | 0 | 472 | 0 | 0 | 0 | 0 | 0 | 6143.03 |
| HXI-118425 | Officine Varaldo S.p.A. | 3293.05 | -1182.26 | 165 | 10416 | 0 | 2632.5 | 0 | 3048.83 | 275 | 1819.21 | 150 | 20617.3 |
| HXI-118426 | Vetrella Automazione S.r.l. | 2136.89 | 0 | 165 | 6641.6 | 1660.4 | 1755 | 0 | 0 | 0 | 1196.31 | 150 | 13705.2 |
| HXI-118427 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | 3933.72 | 15000 | 165 | 11468.8 | 0 | 1062 | 0 | 0 | 0 | 0 | 0 | 31629.5 |
| Total |   | 40979 | 0 | 2640 | 124846 | 9024.4 | 23970.5 | 5620 | 4195 | 275 | 14961.4 | 1350 | 227862 |

**Sheet: Rates**

| Rates and terms |   |   |
|---|---|---|
| Blue = entered from the source document. Every other sheet reads its rates from here. |   |   |
| Item | Value | Source |
| Job | HXI-26-0417 | Ticket INTB-20814 |
| First invoice number (HXI-) | 118406 | Invoice template, desk note: next free number |
| Invoice date, billing run | 2026-11-30 | Ticket INTB-20814 |
| Invoice date, demurrage invoices | 2026-11-20 | Last working day before our 30-day limit of 21 Nov 2026. See Container 2 costs, section D |
| Payment terms, days | 30 | Agreement HXI-NRA-26-0417, clause 10 |
| Inbound freight, per RT | 245 | Agreement HXI-NRA-26-0417, clause 3 |
| Minimum RT per house bill | 1 | Agreement HXI-NRA-26-0417, clause 3 |
| US customs entry, per inbound house bill | 165 | Agreement HXI-NRA-26-0417, clause 4 |
| Forwarding fee, per return house bill | 150 | Agreement HXI-NRA-26-0417, clause 6 |
| CITDO contribution: RT covered per member | 6 | Agreement HXI-NRA-26-0417, clause 8 |
| CITDO contribution: limit in total | 15000 | Agreement HXI-NRA-26-0417, clause 8 |
| Material handling CR, per cwt | 112 | BCM Americas 2026 Exhibitor Services Rates, material handling |
| Material handling SH, per cwt | 145.6 | BCM Americas 2026 Exhibitor Services Rates, material handling |
| Material handling minimum, cwt | 2 | BCM Americas 2026 Exhibitor Services Rates, material handling |
| Pounds per kilogram | 2.2046 | BCM Americas 2026 Exhibitor Services Rates, material handling |
| Overtime surcharge on material handling | 0.25 | BCM Americas 2026 Exhibitor Services Rates, overtime surcharge |
| Forklift 5,000 lb, ST per hour | 236 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Forklift 5,000 lb, OT per hour | 354 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Forklift 5,000 lb, DT per hour | 472 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Forklift 15,000 lb, ST per hour | 318 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Forklift 15,000 lb, OT per hour | 477 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Forklift 15,000 lb, DT per hour | 636 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Rigging crew, ST per hour | 585 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Rigging crew, OT per hour | 877.5 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Rigging crew, DT per hour | 1170 | BCM Americas 2026 Exhibitor Services Rates, forklifts and rigging |
| Straight time from | 08:00 | BCM Americas 2026 Exhibitor Services Rates, hours |
| Straight time to | 16:30 | BCM Americas 2026 Exhibitor Services Rates, hours |
| TAL demurrage, days 1 to 4 | 310 | TAL tariff TRLN-201 Rule 21, quoted on TAL-D-771903 |
| TAL demurrage, days 5 to 8 | 465 | As above |
| TAL demurrage, day 9 onward | 690 | As above |
| TAL detention, days 1 to 5 | 145 | TAL tariff TRLN-201 Rule 21, quoted on TAL-D-771655 |
| TAL detention, day 6 onward | 215 | As above |
| Days allowed to issue a demurrage or detention invoice | 30 | 46 CFR 541.7: carrier, from the last day charged; NVOCC, from the date of the carrier invoice |
| Midway ocean, per W/M | 118 | Midway MCL-26-9083 |
| Midway CFS, per W/M | 14 | Midway MCL-26-9083 |
| Midway documentation, per house bill | 45 | Midway MCL-26-9083 |

**Sheet: Customers**

| Customers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From customer\_master.csv and Schedule A of the agreement |   |   |   |   |   |   |   |   |   |
| Account | Legal name | Address | Postcode and city | Country | VAT no. | House bill | Booth | Schedule A status | Invoice email |
| IT44010 | Barbolini Impianti S.r.l. | Via dell'Artigianato 18 | 41126 Modena (MO) | Italy | IT03318840369 | HXIG-2609-01 | S-2410 | M | contabilita@barbolini-impianti.example |
| IT44017 | Casalgrande Forni S.p.A. | Via Statale 467 n. 92 | 42013 Casalgrande (RE) | Italy | IT01947720355 | HXIG-2609-02 | S-2416 | M | amministrazione@casalgrandeforni.example |
| IT44024 | Dolcemec S.r.l. | Via del Triumvirato 44 | 40132 Bologna (BO) | Italy | IT02871150378 | HXIG-2609-03 | S-2421 | M | contabilita@dolcemec.example |
| IT44031 | Fredda Linea S.r.l. | Strada della Romagna 211 | 61121 Pesaro (PU) | Italy | IT02240970416 | HXIG-2609-04 | S-2427 | M | amministrazione@freddalinea.example |
| IT44038 | Incarto Rapido S.r.l. | Via Zanardi 377 | 40131 Bologna (BO) | Italy | IT03027710373 | HXIG-2609-05 | S-2433 | M | contabilita@incartorapido.example |
| IT44045 | Lamberti &amp; Zorzi S.n.c. | Via Vecchia Ferriera 60 | 36100 Vicenza (VI) | Italy | IT02614470241 | HXIG-2609-06 | S-2438 | M | amministrazione@lambertizorzi.example |
| IT44052 | Modulpan S.p.A. | Via Lisbona 9 | 35127 Padova (PD) | Italy | IT00954310283 | HXIG-2609-07 | S-2504 | M | contabilita@modulpan.example |
| IT44059 | Nastri Tre Torri S.r.l. | Via Cristoforo Colombo 26 | 40131 Bologna (BO) | Italy | IT03390220372 | HXIG-2609-08 | S-2512 | M | amministrazione@nastritretorri.example |
| IT44066 | Pesatura Adige S.r.l. | Via Innsbruck 31 | 38121 Trento (TN) | Italy | IT01893060226 | HXIG-2609-09 | S-2517 | M | contabilita@pesaturaadige.example |
| IT44073 | Raffinatrici Piemonte S.r.l. | Strada del Francese 132 | 10156 Torino (TO) | Italy | IT08842310014 | HXIG-2609-10 | S-2522 | M | amministrazione@raffinatricipiemonte.example |
| IT44080 | Stampi Orobici S.r.l. | Via per Grumello 45 | 24127 Bergamo (BG) | Italy | IT03164480167 | HXIG-2609-11 | S-2529 | M | contabilita@stampiorobici.example |
| IT44087 | Tecnoglassa S.r.l. | Via Mantova 73 | 43122 Parma (PR) | Italy | IT02455530343 | HXIG-2609-12 | S-2535 | M | amministrazione@tecnoglassa.example |
| IT44094 | Umidor Celle S.r.l. | Via dell'Industria 5 | 31057 Silea (TV) | Italy | IT04110950262 | HXIG-2609-13 | S-2540 | M | contabilita@umidorcelle.example |
| IT44101 | Officine Varaldo S.p.A. | Via Borzoli 121 | 16153 Genova (GE) | Italy | IT01377660994 | HXIG-2609-14 | S-2546 | M | amministrazione@officinevaraldo.example |
| IT44108 | Vetrella Automazione S.r.l. | Via Cassia km 79 | 01100 Viterbo (VT) | Italy | IT01902640560 | HXIG-2609-15 | S-2551 | Guest | contabilita@vetrella-automazione.example |
| IT44115 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | Via Larga 23 | 20122 Milano (MI) | Italy | IT97483310154 | HXIG-2609-16 | S-2400 | Organizer | amministrazione@citdo.example |

**Sheet: Tally**

| Genoa CFS tally: volume and weight by crate |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From tally\_receiving\_loadout.xlsx, sheet CFS tally Genoa. Column K recomputes m3 from the crate dimensions. |   |   |   |   |   |   |   |   |   |   |   |   |
| Container | Tallied | House bill | Shipper | Crate | Contents | L cm | W cm | H cm | m3 on tally | m3 from dimensions | Agrees | Gross kg |
| TRLU8044173 | 2026-09-02 | HXIG-2609-01 | Barbolini Impianti S.r.l. | BAR-01 | Planetary mixer 120 L | 235 | 180 | 212 | 8.968 | 8.968 | OK | 1480 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-01 | Barbolini Impianti S.r.l. | BAR-02 | Bowl lifter | 190 | 140 | 185 | 4.921 | 4.921 | OK | 820 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-01 | Barbolini Impianti S.r.l. | BAR-03 | Dough divider | 160 | 125 | 170 | 3.4 | 3.4 | OK | 905 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-01 | Barbolini Impianti S.r.l. | BAR-04 | Spares and control cabinet | 120 | 100 | 130 | 1.56 | 1.56 | OK | 415 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-03 | Dolcemec S.r.l. | DOL-01 | Depositor head | 210 | 150 | 168 | 5.292 | 5.292 | OK | 1290 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-03 | Dolcemec S.r.l. | DOL-02 | Conveyor bed, 2 sections | 280 | 92 | 110 | 2.834 | 2.834 | OK | 860 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-03 | Dolcemec S.r.l. | DOL-03 | Tooling | 120 | 100 | 125 | 1.5 | 1.5 | OK | 540 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-04 | Fredda Linea S.r.l. | FRE-01 | Blast chiller cabinet | 235 | 165 | 225 | 8.724 | 8.724 | OK | 1620 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-04 | Fredda Linea S.r.l. | FRE-02 | Condensing unit | 140 | 110 | 145 | 2.233 | 2.233 | OK | 760 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-04 | Fredda Linea S.r.l. | FRE-03 | Shelving and racks | 120 | 100 | 85 | 1.02 | 1.02 | OK | 395 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-06 | Lamberti &amp; Zorzi S.n.c. | LAM-01 | Benchtop sheeter | 165 | 105 | 138 | 2.391 | 2.391 | OK | 612 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-06 | Lamberti &amp; Zorzi S.n.c. | LAM-02 | Stand and accessories | 150 | 90 | 125 | 1.688 | 1.688 | OK | 318 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-07 | Modulpan S.p.A. | MOD-01 | Proofer module A | 240 | 180 | 205 | 8.856 | 8.856 | OK | 1720 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-07 | Modulpan S.p.A. | MOD-02 | Proofer module B | 190 | 175 | 95 | 3.159 | 3.159 | OK | 1630 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-11 | Stampi Orobici S.r.l. | STA-01 | Steel mould sets, case 1 | 120 | 80 | 88 | 0.845 | 0.845 | OK | 1265 |
| TRLU8044173 | 2026-09-02 | HXIG-2609-11 | Stampi Orobici S.r.l. | STA-02 | Steel mould sets, case 2 | 110 | 80 | 86 | 0.757 | 0.757 | OK | 1088 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-10 | Raffinatrici Piemonte S.r.l. | RAF-01 | Three-roll refiner | 205 | 130 | 155 | 4.131 | 4.131 | OK | 4980 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-10 | Raffinatrici Piemonte S.r.l. | RAF-02 | Ball mill | 120 | 105 | 140 | 1.764 | 1.764 | OK | 1890 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-12 | Tecnoglassa S.r.l. | TEC-01 | Enrober tunnel | 325 | 135 | 160 | 7.02 | 7.02 | OK | 1670 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-12 | Tecnoglassa S.r.l. | TEC-02 | Tempering unit | 145 | 110 | 175 | 2.791 | 2.791 | OK | 724 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-12 | Tecnoglassa S.r.l. | TEC-03 | Pump and pipework | 110 | 80 | 40 | 0.352 | 0.352 | OK | 128 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-13 | Umidor Celle S.r.l. | UMI-01 | Humidity cell, panels | 245 | 125 | 170 | 5.206 | 5.206 | OK | 1180 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-13 | Umidor Celle S.r.l. | UMI-02 | Generator, doors | 150 | 112 | 145 | 2.436 | 2.436 | OK | 742 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-15 | Vetrella Automazione S.r.l. | VET-01 | Pick-and-place cell | 230 | 165 | 168 | 6.376 | 6.376 | OK | 1385 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-15 | Vetrella Automazione S.r.l. | VET-02 | Robot controller | 110 | 90 | 140 | 1.386 | 1.386 | OK | 410 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-15 | Vetrella Automazione S.r.l. | VET-03 | Guarding panels | 200 | 60 | 80 | 0.96 | 0.96 | OK | 426 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-16 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | CIT-01 | Pavilion structure, aluminium frames | 300 | 115 | 160 | 5.52 | 5.52 | OK | 1490 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-16 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | CIT-02 | Pavilion panels and graphics | 305 | 120 | 145 | 5.307 | 5.307 | OK | 1120 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-16 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | CIT-03 | Furniture, lighting | 225 | 120 | 135 | 3.645 | 3.645 | OK | 690 |
| TRLU8045523 | 2026-09-03 | HXIG-2609-16 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | CIT-04 | Catalogues and giveaways | 120 | 100 | 132 | 1.584 | 1.584 | OK | 512 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-02 | Casalgrande Forni S.p.A. | CAS-01 | Deck oven, lower section | 265 | 215 | 150 | 8.546 | 8.546 | OK | 2260 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-02 | Casalgrande Forni S.p.A. | CAS-02 | Deck oven, upper section | 265 | 215 | 118 | 6.723 | 6.723 | OK | 1735 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-02 | Casalgrande Forni S.p.A. | CAS-03 | Loader/setter | 230 | 110 | 96 | 2.429 | 2.429 | OK | 610 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-02 | Casalgrande Forni S.p.A. | CAS-04 | Hood and flue parts | 180 | 112 | 74 | 1.492 | 1.492 | OK | 395 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-05 | Incarto Rapido S.r.l. | INC-01 | Flow-wrap machine | 310 | 120 | 165 | 6.138 | 6.138 | OK | 1380 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-05 | Incarto Rapido S.r.l. | INC-02 | Infeed belt | 205 | 80 | 95 | 1.558 | 1.558 | OK | 425 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-05 | Incarto Rapido S.r.l. | INC-03 | Film reels, samples | 120 | 80 | 78 | 0.749 | 0.749 | OK | 236 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-07 | Modulpan S.p.A. | MOD-03 | Control and drive module | 215 | 155 | 142 | 4.732 | 4.732 | OK | 1240 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-07 | Modulpan S.p.A. | MOD-04 | Trays and trolley set | 180 | 110 | 125 | 2.475 | 2.475 | OK | 688 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-08 | Nastri Tre Torri S.r.l. | NAS-01 | Spiral conveyor, drum | 190 | 185 | 128 | 4.499 | 4.499 | OK | 940 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-08 | Nastri Tre Torri S.r.l. | NAS-02 | Belt rolls and frame parts | 210 | 95 | 122 | 2.434 | 2.434 | OK | 706 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-09 | Pesatura Adige S.r.l. | PES-01 | Checkweigher | 178 | 96 | 142 | 2.426 | 2.426 | OK | 735 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-09 | Pesatura Adige S.r.l. | PES-02 | Reject unit, display | 120 | 80 | 132 | 1.267 | 1.267 | OK | 352 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-14 | Officine Varaldo S.p.A. | VAR-01 | Biscuit rotary moulder | 240 | 170 | 178 | 7.262 | 7.262 | OK | 2230 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-14 | Officine Varaldo S.p.A. | VAR-02 | Scrap return conveyor | 250 | 95 | 105 | 2.494 | 2.494 | OK | 596 |
| TRLU8062937 | 2026-09-04 | HXIG-2609-14 | Officine Varaldo S.p.A. | VAR-03 | Die rolls | 185 | 120 | 166 | 3.685 | 3.685 | OK | 1310 |
| Total |   |   |   |   |   |   |   |   | 165.535 | 165.535 |   | 48903 |

**Sheet: RT and contribution**

| Revenue tons, inbound freight and the CITDO contribution |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RT = greater of m3 and tonnes for the house bill as a whole (clause 3). Contribution = 245.00 on the first 6.000 RT of each member, reduced in the same proportion to the 15,000.00 limit (clause 8). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| House bill | Shipper | Status | m3 | kg | RT | Booked m3 | Inbound freight USD | RT counted for contribution | Entitlement before limit USD | Share in cents, exact | Whole cents | Fraction | Order for spare cents | Contribution USD |
| HXIG-2609-01 | Barbolini Impianti S.r.l. | M | 18.849 | 3620 | 18.849 | 14.1 | 4618.01 | 6 | 1470 | 118227 | 118226 | 0.601 | 1 | 1182.27 |
| HXIG-2609-02 | Casalgrande Forni S.p.A. | M | 19.19 | 5000 | 19.19 | 14.2 | 4701.55 | 6 | 1470 | 118227 | 118226 | 0.601 | 2 | 1182.27 |
| HXIG-2609-03 | Dolcemec S.r.l. | M | 9.626 | 2690 | 9.626 | 9.6 | 2358.37 | 6 | 1470 | 118227 | 118226 | 0.601 | 3 | 1182.27 |
| HXIG-2609-04 | Fredda Linea S.r.l. | M | 11.977 | 2775 | 11.977 | 11 | 2934.37 | 6 | 1470 | 118227 | 118226 | 0.601 | 4 | 1182.27 |
| HXIG-2609-05 | Incarto Rapido S.r.l. | M | 8.445 | 2041 | 8.445 | 8.4 | 2069.03 | 6 | 1470 | 118227 | 118226 | 0.601 | 5 | 1182.27 |
| HXIG-2609-06 | Lamberti &amp; Zorzi S.n.c. | M | 4.079 | 930 | 4.079 | 4.1 | 999.36 | 4.079 | 999.355 | 80374.4 | 80374 | 0.3842 | 14 | 803.74 |
| HXIG-2609-07 | Modulpan S.p.A. | M | 19.222 | 5278 | 19.222 | 19.2 | 4709.39 | 6 | 1470 | 118227 | 118226 | 0.601 | 6 | 1182.27 |
| HXIG-2609-08 | Nastri Tre Torri S.r.l. | M | 6.933 | 1646 | 6.933 | 6.2 | 1698.59 | 6 | 1470 | 118227 | 118226 | 0.601 | 7 | 1182.27 |
| HXIG-2609-09 | Pesatura Adige S.r.l. | M | 3.693 | 1087 | 3.693 | 3.7 | 904.79 | 3.693 | 904.785 | 72768.5 | 72768 | 0.4729 | 13 | 727.68 |
| HXIG-2609-10 | Raffinatrici Piemonte S.r.l. | M | 5.895 | 6870 | 6.87 | 5.9 | 1683.15 | 6 | 1470 | 118227 | 118226 | 0.601 | 8 | 1182.27 |
| HXIG-2609-11 | Stampi Orobici S.r.l. | M | 1.602 | 2353 | 2.353 | 1.6 | 576.49 | 2.353 | 576.485 | 46364.5 | 46364 | 0.532 | 12 | 463.64 |
| HXIG-2609-12 | Tecnoglassa S.r.l. | M | 10.163 | 2522 | 10.163 | 10.2 | 2489.94 | 6 | 1470 | 118227 | 118226 | 0.601 | 9 | 1182.26 |
| HXIG-2609-13 | Umidor Celle S.r.l. | M | 7.642 | 1922 | 7.642 | 7.6 | 1872.29 | 6 | 1470 | 118227 | 118226 | 0.601 | 10 | 1182.26 |
| HXIG-2609-14 | Officine Varaldo S.p.A. | M | 13.441 | 4136 | 13.441 | 13.4 | 3293.05 | 6 | 1470 | 118227 | 118226 | 0.601 | 11 | 1182.26 |
| HXIG-2609-15 | Vetrella Automazione S.r.l. | Guest | 8.722 | 2221 | 8.722 | 8.8 | 2136.89 | 0 | 0 |   |   |   |   | 0 |
| HXIG-2609-16 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | Organizer | 16.056 | 3812 | 16.056 | 17.5 | 3933.72 | 0 | 0 |   |   |   |   | 0 |
| Total |   |   | 165.535 | 48903 | 167.261 | 155.5 | 40979 | 76.125 | 18650.6 |   | 1499992 |   |   | 15000 |
| Members' entitlements, total |   |   |   |   |   |   |   |   | 18650.6 |   |   |   |   |   |
| Contribution payable (limit applied) |   |   |   |   |   |   |   |   | 15000 |   |   |   |   |   |
| Spare cents to place |   |   |   |   |   |   |   |   | 8 |   |   |   |   |   |
| Effective contribution per RT counted |   |   |   |   |   |   |   |   | 197.044 |   |   |   |   |   |
| Spare cents go to the largest fractions first; equal fractions go in house bill order. This makes the 14 shares total exactly 15,000.00, so four shares are one cent below normal rounding. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Material handling**

| Material handling and overtime surcharge |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line on the receiving and load-out reports is rated on its own. Weight is rounded up to the next 100 lb. Scale weight governs; kg x 2.20462 where not scaled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Dock receiving, inbound |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Date | Time | Container | Exhibitor | House bill | Pieces | Class | Scale lb | Tally kg | Weight used, lb | cwt | Rate per cwt | Charge USD | On overtime | 25% surcharge billed USD |
| DR-7141 | 2026-10-13 | 10:05 | TRLU8044173 | Barbolini Impianti S.r.l. | HXIG-2609-01 | 4 | CR | 7980 |   | 7980 | 80 | 112 | 8960 | No | 0 |
| DR-7142 | 2026-10-13 | 10:05 | TRLU8044173 | Dolcemec S.r.l. | HXIG-2609-03 | 3 | CR | 5950 |   | 5950 | 60 | 112 | 6720 | No | 0 |
| DR-7143 | 2026-10-13 | 10:05 | TRLU8044173 | Fredda Linea S.r.l. | HXIG-2609-04 | 3 | CR | 6155 |   | 6155 | 62 | 112 | 6944 | No | 0 |
| DR-7144 | 2026-10-13 | 10:05 | TRLU8044173 | Lamberti &amp; Zorzi S.n.c. | HXIG-2609-06 | 2 | CR | 2070 |   | 2070 | 21 | 112 | 2352 | No | 0 |
| DR-7145 | 2026-10-13 | 10:05 | TRLU8044173 | Modulpan S.p.A. | HXIG-2609-07 | 2 | CR | 7365 |   | 7365 | 74 | 112 | 8288 | No | 0 |
| DR-7146 | 2026-10-13 | 10:05 | TRLU8044173 | Stampi Orobici S.r.l. | HXIG-2609-11 | 2 | CR | 5185 |   | 5185 | 52 | 112 | 5824 | No | 0 |
| DR-7147 | 2026-10-14 | 09:40 | TRLU8045523 | Raffinatrici Piemonte S.r.l. | HXIG-2609-10 | 2 | CR | 15190 |   | 15190 | 152 | 112 | 17024 | No | 0 |
| DR-7148 | 2026-10-14 | 09:40 | TRLU8045523 | Tecnoglassa S.r.l. | HXIG-2609-12 | 3 | CR | 5595 |   | 5595 | 56 | 112 | 6272 | No | 0 |
| DR-7149 | 2026-10-14 | 09:40 | TRLU8045523 | Umidor Celle S.r.l. | HXIG-2609-13 | 2 | CR | 4275 |   | 4275 | 43 | 112 | 4816 | No | 0 |
| DR-7150 | 2026-10-14 | 09:40 | TRLU8045523 | Vetrella Automazione S.r.l. | HXIG-2609-15 | 1 | SH | 3045 |   | 3045 | 31 | 145.6 | 4513.6 | No | 0 |
| DR-7151 | 2026-10-14 | 09:40 | TRLU8045523 | Vetrella Automazione S.r.l. | HXIG-2609-15 | 2 | CR | 1845 |   | 1845 | 19 | 112 | 2128 | No | 0 |
| DR-7152 | 2026-10-14 | 09:40 | TRLU8045523 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | HXIG-2609-16 | 2 | SH | 5770 |   | 5770 | 58 | 145.6 | 8444.8 | No | 0 |
| DR-7153 | 2026-10-14 | 09:40 | TRLU8045523 | Consorzio Italiano Tecnologie Dolciarie (CITDO) | HXIG-2609-16 | 2 | CR | 2665 |   | 2665 | 27 | 112 | 3024 | No | 0 |
| DR-7154 | 2026-10-17 | 09:20 | TRLU8062937 | Casalgrande Forni S.p.A. | HXIG-2609-02 | 4 | CR |   | 5000 | 11023.1 | 111 | 112 | 12432 | Yes | 0 |
| DR-7155 | 2026-10-17 | 09:20 | TRLU8062937 | Incarto Rapido S.r.l. | HXIG-2609-05 | 3 | CR |   | 2041 | 4499.6 | 45 | 112 | 5040 | Yes | 0 |
| DR-7156 | 2026-10-17 | 09:20 | TRLU8062937 | Modulpan S.p.A. | HXIG-2609-07 | 2 | CR |   | 1928 | 4250.5 | 43 | 112 | 4816 | Yes | 0 |
| DR-7157 | 2026-10-17 | 09:20 | TRLU8062937 | Nastri Tre Torri S.r.l. | HXIG-2609-08 | 2 | CR |   | 1646 | 3628.8 | 37 | 112 | 4144 | Yes | 0 |
| DR-7158 | 2026-10-17 | 09:20 | TRLU8062937 | Pesatura Adige S.r.l. | HXIG-2609-09 | 2 | CR |   | 1087 | 2396.4 | 24 | 112 | 2688 | Yes | 0 |
| DR-7159 | 2026-10-17 | 09:20 | TRLU8062937 | Officine Varaldo S.p.A. | HXIG-2609-14 | 3 | CR |   | 4210 | 9281.5 | 93 | 112 | 10416 | Yes | 0 |
| Total |   |   |   |   |   |   |   |   |   |   | 1088 |   | 124846 |   | 0 |
| B. Load-out, outbound: overtime surcharge only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load-out | Date | Time |   | Exhibitor | House bill | Pieces | Class | Scale lb |   | Weight used, lb | cwt | Rate per cwt | Base for surcharge USD | On overtime | 25% surcharge billed USD |
| LO-3311 | 2026-10-24 | 10:15 |   | Barbolini Impianti S.r.l. | HXIG-2609-01 | 3 | CR | 5895 |   | 5895 | 59 | 112 | 6608 | Yes | 1652 |
| LO-3312 | 2026-10-24 | 13:30 |   | Casalgrande Forni S.p.A. | HXIG-2609-02 | 4 | CR | 10860 |   | 10860 | 109 | 112 | 12208 | Yes | 3052 |
| LO-3313 | 2026-10-26 | 09:10 |   | Dolcemec S.r.l. | HXIG-2609-03 | 3 | CR | 5840 |   | 5840 | 59 | 112 | 6608 | No | 0 |
| LO-3314 | 2026-10-23 | 18:40 |   | Incarto Rapido S.r.l. | HXIG-2609-05 | 2 | CR | 3920 |   | 3920 | 40 | 112 | 4480 | Yes | 1120 |
| LO-3315 | 2026-10-26 | 11:00 |   | Modulpan S.p.A. | HXIG-2609-07 | 4 | CR | 11460 |   | 11460 | 115 | 112 | 12880 | No | 0 |
| LO-3316 | 2026-10-26 | 13:20 |   | Raffinatrici Piemonte S.r.l. | HXIG-2609-10 | 2 | CR | 14920 |   | 14920 | 150 | 112 | 16800 | No | 0 |
| LO-3317 | 2026-10-24 | 08:30 |   | Tecnoglassa S.r.l. | HXIG-2609-12 | 3 | CR | 5475 |   | 5475 | 55 | 112 | 6160 | Yes | 1540 |
| LO-3318 | 2026-10-26 | 14:30 |   | Officine Varaldo S.p.A. | HXIG-2609-14 | 3 | CR | 9120 |   | 9120 | 92 | 112 | 10304 | No | 0 |
| LO-3319 | 2026-10-24 | 15:10 |   | Vetrella Automazione S.r.l. | HXIG-2609-15 | 1 | SH | 3005 |   | 3005 | 31 | 145.6 | 4513.6 | Yes | 1128.4 |
| LO-3320 | 2026-10-24 | 15:10 |   | Vetrella Automazione S.r.l. | HXIG-2609-15 | 2 | CR | 1820 |   | 1820 | 19 | 112 | 2128 | Yes | 532 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 9024.4 |

… (more columns in the original file)

**Sheet: Work tickets**

| Forklift and rigging tickets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the signed tickets. One-hour minimum per ticket, then half-hour steps rounded up, at the rate for the period worked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Date | House bill | Equipment | Code | Start | Stop | Billed from | Worked ST h | Worked OT h | Worked DT h | Billed ST h | Billed OT h | Billed DT h | ST rate | OT rate |
| 48207 | 2026-10-14 | HXIG-2609-01 | Rigging crew, 2 riggers and forklift | RIG | 09:00 | 12:00 | 09:00 | 3 | 0 | 0 | 3 | 0 | 0 | 585 | 877.5 |
| 48209 | 2026-10-14 | HXIG-2609-11 | Forklift 5,000 lb with operator | F5 | 10:20 | 10:50 | 10:20 | 0.5 | 0 | 0 | 1 | 0 | 0 | 236 | 354 |
| 48212 | 2026-10-14 | HXIG-2609-04 | Forklift 15,000 lb with operator | F15 | 13:00 | 14:30 | 13:00 | 1.5 | 0 | 0 | 1.5 | 0 | 0 | 318 | 477 |
| 48213 | 2026-10-14 | HXIG-2609-03 | Rigging crew, 2 riggers and forklift | RIG | 15:00 | 18:00 | 15:00 | 1.5 | 1.5 | 0 | 1.5 | 1.5 | 0 | 585 | 877.5 |
| 48216 | 2026-10-15 | HXIG-2609-12 | Rigging crew, 2 riggers and forklift | RIG | 09:00 | 13:00 | 10:30 | 2.5 | 0 | 0 | 2.5 | 0 | 0 | 585 | 877.5 |
| 48218 | 2026-10-15 | HXIG-2609-10 | Forklift 15,000 lb with operator | F15 | 08:30 | 10:30 | 08:30 | 2 | 0 | 0 | 2 | 0 | 0 | 318 | 477 |
| 48219 | 2026-10-15 | HXIG-2609-15 | Rigging crew, 2 riggers and forklift | RIG | 13:00 | 16:00 | 13:00 | 3 | 0 | 0 | 3 | 0 | 0 | 585 | 877.5 |
| 48221 | 2026-10-15 | HXIG-2609-16 | Forklift 5,000 lb with operator | F5 | 08:00 | 12:30 | 08:00 | 4.5 | 0 | 0 | 4.5 | 0 | 0 | 236 | 354 |
| 48222 | 2026-10-16 | HXIG-2609-13 | Forklift 5,000 lb with operator | F5 | 09:15 | 11:00 | 09:15 | 1.75 | 0 | 0 | 2 | 0 | 0 | 236 | 354 |
| 48224 | 2026-10-18 | HXIG-2609-01 | Forklift 5,000 lb with operator | F5 | 10:00 | 12:00 | 10:00 | 0 | 0 | 2 | 0 | 0 | 2 | 236 | 354 |
| 48226 | 2026-10-19 | HXIG-2609-02 | Rigging crew, 2 riggers and forklift | RIG | 08:00 | 12:30 | 08:00 | 4.5 | 0 | 0 | 4.5 | 0 | 0 | 585 | 877.5 |
| 48227 | 2026-10-19 | HXIG-2609-05 | Forklift 5,000 lb with operator | F5 | 08:30 | 10:00 | 08:30 | 1.5 | 0 | 0 | 1.5 | 0 | 0 | 236 | 354 |
| 48228 | 2026-10-19 | HXIG-2609-14 | Rigging crew, 2 riggers and forklift | RIG | 09:00 | 11:30 | 09:00 | 2.5 | 0 | 0 | 2.5 | 0 | 0 | 585 | 877.5 |
| 48229 | 2026-10-19 | HXIG-2609-07 | Rigging crew, 2 riggers and forklift | RIG | 13:00 | 15:00 | 15:00 | 0 | 0 | 0 | 0 | 0 | 0 | 585 | 877.5 |
| 48230 | 2026-10-19 | HXIG-2609-07 | Rigging crew, 2 riggers and forklift | RIG | 13:00 | 16:30 | 13:00 | 3.5 | 0 | 0 | 3.5 | 0 | 0 | 585 | 877.5 |
| 48232 | 2026-10-19 | HXIG-2609-08 | Forklift 5,000 lb with operator | F5 | 14:00 | 15:30 | 14:00 | 1.5 | 0 | 0 | 1.5 | 0 | 0 | 236 | 354 |
| 48237 | 2026-10-23 | HXIG-2609-05 | Forklift 5,000 lb with operator | F5 | 17:00 | 18:30 | 17:00 | 0 | 1.5 | 0 | 0 | 1.5 | 0 | 236 | 354 |
| 48239 | 2026-10-24 | HXIG-2609-02 | Rigging crew, 2 riggers and forklift | RIG | 09:00 | 12:30 | 09:00 | 0 | 3.5 | 0 | 0 | 3.5 | 0 | 585 | 877.5 |
| 48241 | 2026-10-24 | HXIG-2609-12 | Rigging crew, 2 riggers and forklift | RIG | 07:00 | 08:00 | 07:00 | 0 | 1 | 0 | 0 | 1 | 0 | 585 | 877.5 |
| 48244 | 2026-10-26 | HXIG-2609-14 | Rigging crew, 2 riggers and forklift | RIG | 10:00 | 12:00 | 10:00 | 2 | 0 | 0 | 2 | 0 | 0 | 585 | 877.5 |
| 48245 | 2026-10-26 | HXIG-2609-10 | Forklift 15,000 lb with operator | F15 | 10:30 | 12:00 | 10:30 | 1.5 | 0 | 0 | 1.5 | 0 | 0 | 318 | 477 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Container 2 costs**

| Container costs outside the rate: demurrage, detention and the Newark exam |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Clause 5: at cost. The participant whose act or omission caused a cost bears it; otherwise the shippers in the container share by RT. |   |   |   |   |   |   |   |   |
| A. TRLU8062937, day by day. TAL demurrage TAL-D-771903 and exam bay occupancy NBX-20931 |   |   |   |   |   |   |   |   |
| Date | Chargeable day | TAL rate USD | Exam bay USD | Who bears it |   |   |   | What held the box that day (source) |
| 2026-10-02 | 1 | 310 | 0 | Six shippers |   |   |   | CBP COMPEX hold on the whole box, waiting for an exam slot (Lakeshore 25 and 29 Sept) |
| 2026-10-03 | 2 | 310 | 0 | Six shippers |   |   |   | As above |
| 2026-10-04 | 3 | 310 | 0 | Six shippers |   |   |   | As above |
| 2026-10-05 | 4 | 310 | 0 | Six shippers |   |   |   | Exam day. Hold and exam applied to the whole box; notice on VAR-03 issued 15:10 |
| 2026-10-06 | 5 | 465 | 95 | Halsted |   |   |   | Lakeshore asked us on 5 Oct, 15:22 ET, to tell Varaldo that day. We had not |
| 2026-10-07 | 6 | 465 | 95 | Halsted |   |   |   | Our notice to Varaldo went at 16:48 Chicago, 23:48 in Genoa |
| 2026-10-08 | 7 | 465 | 95 | Varaldo |   |   |   | Varaldo had the notice this morning. Decision awaited |
| 2026-10-09 | 8 | 465 | 95 | Varaldo |   |   |   | Decision awaited; chased 8 and 9 Oct |
| 2026-10-10 | 9 | 690 | 95 | Varaldo |   |   |   | Decision awaited |
| 2026-10-11 | 10 | 690 | 95 | Varaldo |   |   |   | Decision awaited |
| 2026-10-12 | 11 | 690 | 95 | Varaldo |   |   |   | Varaldo chose option 1 at 10:10 Genoa time; rolls re-crated |
| 2026-10-13 | 12 | 690 | 95 | Varaldo |   |   |   | Old wood destroyed, container released 15:05 |
| 2026-10-14 | 13 | 690 | 0 | Varaldo |   |   |   | First day it could leave. TAL charges the gate-out day, so this day was due in any case |
| 2026-10-15 | 14 | 690 | 0 | Halsted |   |   |   | Passaic, our carrier, missed the 14 Oct 10:00 gate. Out 15 Oct 07:50 |
| Total | 14 | 7240 | 760 |   |   |   |   |   |
| B. Who bears each cost |   |   |   |   |   |   |   |   |
| Vendor invoice | Item |   | Invoiced USD | Shared by six, by RT | Varaldo | Halsted | Difference | Why |
| TAL-D-771903 | Demurrage, 14 days |   | 7240 | 1240 | 4380 | 1620 | 0 | Day by day, section A |
| NBX-20931 | Devan for exam, labor, reload |   | 1485 | 1485 | 0 | 0 | 0 | Random exam of the whole box, six house bills |
| NBX-20931 | Exam bay, 6 to 13 Oct |   | 760 | 0 | 570 | 190 | 0 | Day by day, section A |
| NBX-20931 | Segregate VAR-03 |   | 620 | 0 | 620 | 0 | 0 | No IPPC mark on Varaldo crate VAR-03 |
| NBX-20931 | New ISPM 15 crate |   | 1180 | 0 | 1180 | 0 | 0 | Varaldo chose this option in writing, 12 Oct |
| NBX-20931 | Destruction of old wood |   | 340 | 0 | 340 | 0 | 0 | As above |
| LCB-41960 | Emergency Action Notification |   | 275 | 0 | 275 | 0 | 0 | House bill HXIG-2609-14 only |
| Total |   |   | 11900 | 2725 | 7365 | 1810 | 0 |   |
| C. Shared costs by RT loaded in TRLU8062937 |   |   |   |   |   |   |   |   |
| House bill | Shipper | RT in this container | Demurrage, exact cents | Demurrage share USD | Exam devan, exact cents | Exam devan share USD |   |   |
| HXIG-2609-02 | Casalgrande Forni S.p.A. | 19.19 | 40393.8 | 403.94 | 48374.9 | 483.75 |   |   |
| HXIG-2609-05 | Incarto Rapido S.r.l. | 8.445 | 17776.2 | 177.76 | 21288.5 | 212.88 |   |   |
| HXIG-2609-07 | Modulpan S.p.A. | 7.207 | 15170.3 | 151.7 | 18167.7 | 181.68 |   |   |
| HXIG-2609-08 | Nastri Tre Torri S.r.l. | 6.933 | 14593.6 | 145.94 | 17477 | 174.77 |   |   |
| HXIG-2609-09 | Pesatura Adige S.r.l. | 3.693 | 7773.55 | 77.74 | 9309.45 | 93.09 |   |   |
| HXIG-2609-14 | Officine Varaldo S.p.A. | 13.441 | 28292.5 | 282.92 | 33882.6 | 338.83 |   |   |
| Total |   | 58.909 | 124000 | 1240 | 148500 | 1485 |   |   |
| Per RT, 4 decimals |   |   |   | 21.0494 |   | 25.2084 |   |   |
| Cents: whole cents first, spare cents to the largest fractions, so the shares total the vendor amount exactly. |   |   |   |   |   |   |   |   |
| D. The three TAL invoices: amount and time limits |   |   |   |   |   |   |   |   |
|   | TAL-D-771655 |   | TAL-D-771903 |   | TAL-D-772418 |   |   | Rule |
| Container | TRLU8044173 |   | TRLU8062937 |   | TRLU8045523 |   |   |   |
| Charge | Detention |   | Demurrage |   | Demurrage |   |   |   |
| Free time runs from | 2026-09-28 |   | 2026-09-25 |   | 2026-09-22 |   |   | Detention: gate-out. Demurrage: container available |
| Free time ends | 2026-10-03 |   | 2026-10-01 |   | 2026-09-28 |   |   | Detention 5 calendar days; demurrage 4 working days |
| Last day charged | 2026-10-14 |   | 2026-10-15 |   | 2026-10-01 |   |   | Empty return or gate-out, from the milestones |
| Days charged | 11 |   | 14 |   | 3 |   |   |   |
| Amount recomputed | 2015 |   | 7240 |   | 930 |   |   | TAL tariff TRLN-201 Rule 21 |
| Amount on TAL invoice | 2015 |   | 7240 |   | 930 |   |   |   |
| TAL invoice date | 2026-10-16 |   | 2026-10-22 |   | 2026-11-04 |   |   |   |
| TAL had to invoice by | 2026-11-13 |   | 2026-11-14 |   | 2026-10-31 |   |   | 46 CFR 541.7(a): 30 days from the last day charged |
| TAL in time? | Yes |   | Yes |   | No: not payable |   |   |   |
| We must invoice by | 2026-11-15 |   | 2026-11-21 |   | 2026-12-04 |   |   | 46 CFR 541.7(b): NVOCC, 30 days from the date of the carrier invoice |
| Our invoice date | 2026-11-20 |   | 2026-11-20 |   | 2026-11-20 |   |   |   |
| Can we bill it on? | No: limit passed |   | Yes |   | No |   |   |   |
| What we do | Carried by Halsted |   | Billed on 20 Nov, as section B |   | Not billed. Dispute with TAL |   |   |   |
| Who caused it | CITDO asked for the hold (milestone 30 Sept) |   | Section A |   | CITDO to confirm warehouse slot (milestones 23 and 30 Sept) |   |   | Clause 5: had these been billable they would fall on CITDO, not on the shippers in the box |

**Sheet: Return**

| Return Chicago to Genoa: co-loader charges at cost |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Midway Consolidators MCL-26-9083, 3 Nov 2026. Columns H to L recompute the invoice; column M is the vendor figure. |   |   |   |   |   |   |   |   |   |   |   |   |
| House bill, inbound | House bill, return | Shipper | m3 | kg | W/M | Ocean | CFS | Docs | Recomputed USD | Vendor USD | Agrees | Halsted fee USD |
| HXIG-2609-01 | HXIG-2610R-01 | Barbolini Impianti S.r.l. | 15.449 | 2674 | 15.449 | 1822.98 | 216.29 | 45 | 2084.27 | 2084.27 | OK | 150 |
| HXIG-2609-02 | HXIG-2610R-02 | Casalgrande Forni S.p.A. | 19.19 | 4925 | 19.19 | 2264.42 | 268.66 | 45 | 2578.08 | 2578.08 | OK | 150 |
| HXIG-2609-03 | HXIG-2610R-03 | Dolcemec S.r.l. | 9.626 | 2650 | 9.626 | 1135.87 | 134.76 | 45 | 1315.63 | 1315.63 | OK | 150 |
| HXIG-2609-05 | HXIG-2610R-05 | Incarto Rapido S.r.l. | 7.696 | 1778 | 7.696 | 908.13 | 107.74 | 45 | 1060.87 | 1060.87 | OK | 150 |
| HXIG-2609-07 | HXIG-2610R-07 | Modulpan S.p.A. | 19.222 | 5199 | 19.222 | 2268.2 | 269.11 | 45 | 2582.31 | 2582.31 | OK | 150 |
| HXIG-2609-10 | HXIG-2610R-10 | Raffinatrici Piemonte S.r.l. | 5.895 | 6767 | 6.767 | 798.51 | 94.74 | 45 | 938.25 | 938.25 | OK | 150 |
| HXIG-2609-12 | HXIG-2610R-12 | Tecnoglassa S.r.l. | 10.163 | 2484 | 10.163 | 1199.23 | 142.28 | 45 | 1386.51 | 1386.51 | OK | 150 |
| HXIG-2609-14 | HXIG-2610R-14 | Officine Varaldo S.p.A. | 13.441 | 4136 | 13.441 | 1586.04 | 188.17 | 45 | 1819.21 | 1819.21 | OK | 150 |
| HXIG-2609-15 | HXIG-2610R-15 | Vetrella Automazione S.r.l. | 8.722 | 2188 | 8.722 | 1029.2 | 122.11 | 45 | 1196.31 | 1196.31 | OK | 150 |
| Total |   |   | 109.404 | 32801 | 110.276 | 13012.6 | 1543.86 | 405 | 14961.4 | 14961.4 |   | 1350 |

… (4 more sheets in the original file: Deposits, Carried by Halsted, Ledger check, Checks)

## Cover\_note\_HXI-26-0417.docx

[Open the file](output/Cover_note_HXI-26-0417.docx) · Word document, 39 KB

#### Final billing, job HXI-26-0417: Italian pavilion, BCM Americas 2026

To: Heather Cook, Director, International Freight Ticket INTB-20814 19 November 2026

The set is 22 invoices for USD 227,861.73. Deposits of 67,875.00 are credited, which leaves 159,986.73 to collect. **Six of the invoices, all for demurrage on the container held at Newark, must go out tomorrow, Friday 20 November.** The other 16 are dated 30 November as you asked.

##### What I need from you

1.  **Friday 20 November: release HXI-118406 to 118411 (5,620.00).** Federal Maritime Commission rules give us 30 days from the carrier's invoice of 22 October to bill demurrage on. That ends on Saturday 21 November; after it, the exhibitors do not have to pay. Each invoice certifies that our own performance did not cause the charge, so I left out the days that were ours.

2.  **By 30 November: approve what we carry,** 6,525.00 of cost and 10,761.50 of charges we do not bill (table below).

3.  **By 4 December: dispute Tirreno Atlantic (TAL) invoice TAL-D-772418, 930.00, and do not pay it.** TAL issued it 34 days after the last day charged; its limit is 30.

4.  **A claim on Passaic Valley Cartage: yes or no?** Their missed pickup on 14 October cost us 690.00 of demurrage and turned a Friday delivery into a Saturday overtime crew. I recommend claiming.

5.  **Stephen to write to the customers before the invoices land.** His notes say the other five exhibitors in the Newark container should see none of its costs, and they will. Casalgrande needs an answer on volume, and CITDO needs to know the peak season surcharge is not being billed.

##### What we are billing

| **Charge**                  | **USD**        | **Note**                                                                           |
|-----------------------------|----------------|------------------------------------------------------------------------------------|
| Inbound freight             | 40,978.99      | 167.261 revenue tons (RT) at 245.00. CITDO pays 15,000.00 of it for its 14 members |
| US customs entry            | 2,640.00       | 16 at 165.00                                                                       |
| Material handling           | 124,846.40     | Show rates, on dock receiving weights                                              |
| Load-out overtime surcharge | 9,024.40       | Five exhibitors who loaded out on overtime                                         |
| Forklifts and rigging       | 23,970.50      | 20 signed tickets; the void one is left out                                        |
| Newark demurrage            | 5,620.00       | The six invoices for 20 November                                                   |
| Newark exam and broker      | 4,470.00       | At cost                                                                            |
| Return freight and our fee  | 16,311.44      | Nine returns: 14,961.44 at cost, plus 150.00 each                                  |
| **Total**                   | **227,861.73** | **15 exhibitors 196,232.21; CITDO 31,629.52**                                      |

##### What we are carrying

| **Item**                              | **USD**       | **Why**                                                                                                         |
|---------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------|
| Peak season surcharge                 | 2,700.00      | Clause 9 needs 30 days' notice. Stephen wrote on 10 September, after the cargo was received on 2 to 4 September |
| Detention, container TRLU8044173      | 2,015.00      | Our 30 days to bill it ended on 15 November. A/P stamped the 16 October invoice on 2 November                   |
| Newark demurrage, 6, 7 and 15 October | 1,620.00      | We passed the USDA notice to Varaldo two days late; our trucker missed the 14 October gate                      |
| Newark exam bay, 6 and 7 October      | 190.00        | The same two days                                                                                               |
| **Cost we cannot recover**            | **6,525.00**  |                                                                                                                 |
| Saturday surcharge, Newark container  | 9,884.00      | The 25% applies only when the cause is beyond our control. Here it was our trucker                              |
| Tecnoglassa rigging crew, 1.5 hours   | 877.50        | The crew waited because our dock lift was down                                                                  |
| **Charges we do not bill**            | **10,761.50** |                                                                                                                 |
| **Total**                             | **17,286.50** |                                                                                                                 |

##### Where this differs from Stephen's billing notes

- **Newark container.** Stephen put all the demurrage and the exam bill on Varaldo. With the broker, these costs come to 11,900.00. Clause 5 makes Varaldo pay only what its unmarked crate caused: 7,365.00. The hold began as a random customs exam of the whole box, so the demurrage to 5 October and the unloading, 2,725.00 together, are shared by all six by RT. Varaldo's share of that is 621.75. We carry 1,810.00.

- **Containers TRLU8044173 and TRLU8045523.** He split these by RT. CITDO asked for both holds, so under clause 5 the costs were CITDO's, not the shippers'. Neither can be billed now, for the time-limit reasons above.

- **Casalgrande.** Billed on 19.190 RT, not the 14.2 m3 it booked. Clause 3 uses the Genoa tally, and its return cargo also measured 19.190 m3. The difference is 1,222.55.

- **Surcharges.** The peak season and Saturday surcharges are not billed, as in the table. I followed the rest of his notes.

##### Where to expect an argument

**Varaldo** will say its supplier declared the crate compliant. Our answer: the Genoa tally records no visible mark and loading on Varaldo's instruction, and Varaldo had our notice from 8 October but decided on the 12th. It could also argue that our two late days pushed the box into the 690.00 daily rate. Accepting that would cost us a further 450.00.

##### What I could not check, and points for Olivia

The federal rule (46 CFR 541.7) is not in the folder and I could not look it up, so I worked from my knowledge of it. Please have compliance confirm the 30-day limits before tomorrow's release.

TAL's detention invoice (2,015.00) fell due on 15 November and is still open; its Newark invoice (7,240.00) is due on 21 November. Three billed tickets have no cost in the ledger, and two ledger entries need reversing. Details are on the Guide and Ledger check sheets of the workbook.

## Invoices\_HXI-26-0417.pdf

[Open the file](output/Invoices_HXI-26-0417.pdf) · PDF, 584 KB

```
--- page 1 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE: DEMURRAGE
Invoice no.
HXI-118406
Invoice date
20 November 2026
Account
IT44017
Due date
20 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-02
Bill to
Casalgrande Forni S.p.A.
Via Statale 467 n. 92
42013 Casalgrande (RE), Italy
Attn. Amministrazione
VAT no.
IT01947720355
Event / booth
BCM Americas 2026, Chicago / S-2416
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Demurrage at Newark, 2 to 
5 October 2026, shared
Government exam hold on the whole container. 4 days x 
310.00 = 1,240.00, shared by RT loaded in it: 19.190 of 
58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT.
19.190 RT
21.0494
403.94
Total charges
403.94
Less deposit received: credited on invoice HXI-118413
0.00
Balance due USD
403.94
Bills of lading
House bill HXIG-2609-02; master bill TRLGOA260918106
Container
TRLU8062937, 40' high cube
Port of discharge
Port Newark, NJ
Container available
25 September 2026
Free time allowed
4 working days, 28 September to 1 October 2026
Gate-out full
15 October 2026
Dates charged
2 to 5 October 2026
Rule and daily rates
At cost, without mark-up: Halsted tariff HXPG-001, Rule 14, and agreement clause 5. Daily rates: Tirreno 
Atlantic Line tariff TRLN-201, Rule 21, 40' high cube: days 1 to 4 USD 310, days 5 to 8 USD 465, day 9 
onward USD 690. Carrier invoice TAL-D-771903, 22 October 2026.
Why we bill you
Casalgrande Forni S.p.A. is the shipper on house bill HXIG-2609-02 and a contracting party to agreement 
HXI-NRA-26-0417. Clause 5: a cost caused by one participant is for that participant; otherwise the shippers 
with cargo in the container share it by RT.
Questions, or a request for 
mitigation, refund or waiver
intl.billing@halstedexpo.com, 312-555-0147. What to send: www.halstedexpo.com/freight/invoice-help. 
Write to us by 20 December 2026, 30 days from the invoice date. We will answer within 30 days of 
receiving your request.
Certification
These charges are consistent with the rules of the Federal Maritime Commission on demurrage and 
detention, including 46 CFR Part 541 and 46 CFR 545.5. Halsted's performance did not cause or contribute 
to the charges on this invoice.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118406  |  Page 1 of 1

--- page 2 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE: DEMURRAGE
Invoice no.
HXI-118407
Invoice date
20 November 2026
Account
IT44038
Due date
20 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-05
Bill to
Incarto Rapido S.r.l.
Via Zanardi 377
40131 Bologna (BO), Italy
Attn. Amministrazione
VAT no.
IT03027710373
Event / booth
BCM Americas 2026, Chicago / S-2433
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Demurrage at Newark, 2 to 
5 October 2026, shared
Government exam hold on the whole container. 4 days x 
310.00 = 1,240.00, shared by RT loaded in it: 8.445 of 
58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT.
8.445 RT
21.0494
177.76
Total charges
177.76
Less deposit received: credited on invoice HXI-118416
0.00
Balance due USD
177.76
Bills of lading
House bill HXIG-2609-05; master bill TRLGOA260918106
Container
TRLU8062937, 40' high cube
Port of discharge
Port Newark, NJ
Container available
25 September 2026
Free time allowed
4 working days, 28 September to 1 October 2026
Gate-out full
15 October 2026
Dates charged
2 to 5 October 2026
Rule and daily rates
At cost, without mark-up: Halsted tariff HXPG-001, Rule 14, and agreement clause 5. Daily rates: Tirreno 
Atlantic Line tariff TRLN-201, Rule 21, 40' high cube: days 1 to 4 USD 310, days 5 to 8 USD 465, day 9 
onward USD 690. Carrier invoice TAL-D-771903, 22 October 2026.
Why we bill you
Incarto Rapido S.r.l. is the shipper on house bill HXIG-2609-05 and a contracting party to agreement HXI-
NRA-26-0417. Clause 5: a cost caused by one participant is for that participant; otherwise the shippers 
with cargo in the container share it by RT.
Questions, or a request for 
mitigation, refund or waiver
intl.billing@halstedexpo.com, 312-555-0147. What to send: www.halstedexpo.com/freight/invoice-help. 
Write to us by 20 December 2026, 30 days from the invoice date. We will answer within 30 days of 
receiving your request.
Certification
These charges are consistent with the rules of the Federal Maritime Commission on demurrage and 
detention, including 46 CFR Part 541 and 46 CFR 545.5. Halsted's performance did not cause or contribute 
to the charges on this invoice.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118407  |  Page 1 of 1

--- page 3 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE: DEMURRAGE
Invoice no.
HXI-118408
Invoice date
20 November 2026
Account
IT44052
Due date
20 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-07
Bill to
Modulpan S.p.A.
Via Lisbona 9
35127 Padova (PD), Italy
Attn. Amministrazione
VAT no.
IT00954310283
Event / booth
BCM Americas 2026, Chicago / S-2504
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Demurrage at Newark, 2 to 
5 October 2026, shared
Government exam hold on the whole container. 4 days x 
310.00 = 1,240.00, shared by RT loaded in it: 7.207 of 
58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT.
7.207 RT
21.0494
151.70
Total charges
151.70
Less deposit received: credited on invoice HXI-118418
0.00
Balance due USD
151.70
Bills of lading
House bill HXIG-2609-07; master bill TRLGOA260918106
Container
TRLU8062937, 40' high cube
Port of discharge
Port Newark, NJ
Container available
25 September 2026
Free time allowed
4 working days, 28 September to 1 October 2026
Gate-out full
15 October 2026
Dates charged
2 to 5 October 2026
Rule and daily rates
At cost, without mark-up: Halsted tariff HXPG-001, Rule 14, and agreement clause 5. Daily rates: Tirreno 
Atlantic Line tariff TRLN-201, Rule 21, 40' high cube: days 1 to 4 USD 310, days 5 to 8 USD 465, day 9 
onward USD 690. Carrier invoice TAL-D-771903, 22 October 2026.
Why we bill you
Modulpan S.p.A. is the shipper on house bill HXIG-2609-07 and a contracting party to agreement HXI-NRA-
26-0417. Clause 5: a cost caused by one participant is for that participant; otherwise the shippers with 
cargo in the container share it by RT.
Questions, or a request for 
mitigation, refund or waiver
intl.billing@halstedexpo.com, 312-555-0147. What to send: www.halstedexpo.com/freight/invoice-help. 
Write to us by 20 December 2026, 30 days from the invoice date. We will answer within 30 days of 
receiving your request.
Certification
These charges are consistent with the rules of the Federal Maritime Commission on demurrage and 
detention, including 46 CFR Part 541 and 46 CFR 545.5. Halsted's performance did not cause or contribute 
to the charges on this invoice.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118408  |  Page 1 of 1

--- page 4 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE: DEMURRAGE
Invoice no.
HXI-118409
Invoice date
20 November 2026
Account
IT44059
Due date
20 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-08
Bill to
Nastri Tre Torri S.r.l.
Via Cristoforo Colombo 26
40131 Bologna (BO), Italy
Attn. Amministrazione
VAT no.
IT03390220372
Event / booth
BCM Americas 2026, Chicago / S-2512
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Demurrage at Newark, 2 to 
5 October 2026, shared
Government exam hold on the whole container. 4 days x 
310.00 = 1,240.00, shared by RT loaded in it: 6.933 of 
58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT.
6.933 RT
21.0494
145.94
Total charges
145.94
Less deposit received: credited on invoice HXI-118419
0.00
Balance due USD
145.94
Bills of lading
House bill HXIG-2609-08; master bill TRLGOA260918106
Container
TRLU8062937, 40' high cube
Port of discharge
Port Newark, NJ
Container available
25 September 2026
Free time allowed
4 working days, 28 September to 1 October 2026
Gate-out full
15 October 2026
Dates charged
2 to 5 October 2026
Rule and daily rates
At cost, without mark-up: Halsted tariff HXPG-001, Rule 14, and agreement clause 5. Daily rates: Tirreno 
Atlantic Line tariff TRLN-201, Rule 21, 40' high cube: days 1 to 4 USD 310, days 5 to 8 USD 465, day 9 
onward USD 690. Carrier invoice TAL-D-771903, 22 October 2026.
Why we bill you
Nastri Tre Torri S.r.l. is the shipper on house bill HXIG-2609-08 and a contracting party to agreement HXI-
NRA-26-0417. Clause 5: a cost caused by one participant is for that participant; otherwise the shippers 
with cargo in the container share it by RT.
Questions, or a request for 
mitigation, refund or waiver
intl.billing@halstedexpo.com, 312-555-0147. What to send: www.halstedexpo.com/freight/invoice-help. 
Write to us by 20 December 2026, 30 days from the invoice date. We will answer within 30 days of 
receiving your request.
Certification
These charges are consistent with the rules of the Federal Maritime Commission on demurrage and 
detention, including 46 CFR Part 541 and 46 CFR 545.5. Halsted's performance did not cause or contribute 
to the charges on this invoice.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118409  |  Page 1 of 1

--- page 5 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE: DEMURRAGE
Invoice no.
HXI-118410
Invoice date
20 November 2026
Account
IT44066
Due date
20 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-09
Bill to
Pesatura Adige S.r.l.
Via Innsbruck 31
38121 Trento (TN), Italy
Attn. Amministrazione
VAT no.
IT01893060226
Event / booth
BCM Americas 2026, Chicago / S-2517
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Demurrage at Newark, 2 to 
5 October 2026, shared
Government exam hold on the whole container. 4 days x 
310.00 = 1,240.00, shared by RT loaded in it: 3.693 of 
58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT.
3.693 RT
21.0494
77.74
Total charges
77.74
Less deposit received: credited on invoice HXI-118420
0.00
Balance due USD
77.74
Bills of lading
House bill HXIG-2609-09; master bill TRLGOA260918106
Container
TRLU8062937, 40' high cube
Port of discharge
Port Newark, NJ
Container available
25 September 2026
Free time allowed
4 working days, 28 September to 1 October 2026
Gate-out full
15 October 2026
Dates charged
2 to 5 October 2026
Rule and daily rates
At cost, without mark-up: Halsted tariff HXPG-001, Rule 14, and agreement clause 5. Daily rates: Tirreno 
Atlantic Line tariff TRLN-201, Rule 21, 40' high cube: days 1 to 4 USD 310, days 5 to 8 USD 465, day 9 
onward USD 690. Carrier invoice TAL-D-771903, 22 October 2026.
Why we bill you
Pesatura Adige S.r.l. is the shipper on house bill HXIG-2609-09 and a contracting party to agreement HXI-
NRA-26-0417. Clause 5: a cost caused by one participant is for that participant; otherwise the shippers 
with cargo in the container share it by RT.
Questions, or a request for 
mitigation, refund or waiver
intl.billing@halstedexpo.com, 312-555-0147. What to send: www.halstedexpo.com/freight/invoice-help. 
Write to us by 20 December 2026, 30 days from the invoice date. We will answer within 30 days of 
receiving your request.
Certification
These charges are consistent with the rules of the Federal Maritime Commission on demurrage and 
detention, including 46 CFR Part 541 and 46 CFR 545.5. Halsted's performance did not cause or contribute 
to the charges on this invoice.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118410  |  Page 1 of 1

--- page 6 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE: DEMURRAGE
Invoice no.
HXI-118411
Invoice date
20 November 2026
Account
IT44101
Due date
20 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-14
Bill to
Officine Varaldo S.p.A.
Via Borzoli 121
16153 Genova (GE), Italy
Attn. Amministrazione
VAT no.
IT01377660994
Event / booth
BCM Americas 2026, Chicago / S-2546
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Demurrage at Newark, 2 to 
5 October 2026, shared
Government exam hold on the whole container. 4 days x 
310.00 = 1,240.00, shared by RT loaded in it: 13.441 of 
58.909 RT. 1,240.00 / 58.909 = 21.0494 per RT.
13.441 RT
21.0494
282.92
Demurrage at Newark, 8 and 
9 October 2026
Container held for crate VAR-03 (no IPPC mark), waiting for 
shipper's instructions. Chargeable days 7 and 8, Tirreno 
Atlantic Line rate.
2 days
465.00
930.00
Demurrage at Newark, 10 to 
14 October 2026
VAR-03: instructions received 12 October, re-crated 12 
October, wood destroyed and container released 13 
October, available for pickup 14 October. Chargeable days 9 
to 13, Tirreno Atlantic Line rate.
5 days
690.00
3,450.00
Total charges
4,662.92
Less deposit received: credited on invoice HXI-118425
0.00
Balance due USD
4,662.92
Bills of lading
House bill HXIG-2609-14; master bill TRLGOA260918106
Container
TRLU8062937, 40' high cube
Port of discharge
Port Newark, NJ
Container available
25 September 2026
Free time allowed
4 working days, 28 September to 1 October 2026
Gate-out full
15 October 2026
Dates charged
2 to 5 October 2026 (shared); 8 to 14 October 2026 (crate VAR-03). 6, 7 and 15 October are not charged.
Rule and daily rates
At cost, without mark-up: Halsted tariff HXPG-001, Rule 14, and agreement clause 5. Daily rates: Tirreno 
Atlantic Line tariff TRLN-201, Rule 21, 40' high cube: days 1 to 4 USD 310, days 5 to 8 USD 465, day 9 
onward USD 690. Carrier invoice TAL-D-771903, 22 October 2026.
Why we bill you
Officine Varaldo S.p.A. is the shipper on house bill HXIG-2609-14 and a contracting party to agreement 
HXI-NRA-26-0417. Clause 5: a cost caused by one participant is for that participant; otherwise the shippers 
with cargo in the container share it by RT.
Questions, or a request for 
mitigation, refund or waiver
intl.billing@halstedexpo.com, 312-555-0147. What to send: www.halstedexpo.com/freight/invoice-help. 
Write to us by 20 December 2026, 30 days from the invoice date. We will answer within 30 days of 
receiving your request.
Certification
These charges are consistent with the rules of the Federal Maritime Commission on demurrage and 
detention, including 46 CFR Part 541 and 46 CFR 545.5. Halsted's performance did not cause or contribute 
to the charges on this invoice.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118411  |  Page 1 of 1

--- page 7 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118412
Invoice date
30 November 2026
Account
IT44010
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-01
Return: HXIG-2610R-01
Bill to
Barbolini Impianti S.r.l.
Via dell'Artigianato 18
41126 Modena (MO), Italy
Attn. Amministrazione
VAT no.
IT03318840369
Event / booth
BCM Americas 2026, Chicago / S-2410
Container(s)
TRLU8044173
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 2 Sep: BAR-01 to 04: 8.968 + 4.921 + 3.400 
+ 1.560 = 18.849 m3. Weight 3.620 t is lower, so 1 m3 = 1 
RT. Agreement clause 3.
18.849 RT
245.00
4,618.01
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-01. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7141, Tue 13 Oct, 4 pieces: scale 7,980 lb, 
rounded up to the next 100 lb (1 cwt).
80 cwt
112.00
8,960.00
Overtime surcharge, load-
out (CR)
Load-out LO-3311, Sat 24 Oct, 10:15; Saturday is overtime. 
Scale 5,895 lb, rounded up. 25% x 112.00 per cwt.
59 cwt
28.00
1,652.00
Rigging crew, straight time
Ticket 48207, Wed 14 Oct, 09:00 to 12:00.
3.0 hours
585.00
1,755.00
Forklift 5,000 lb, double time
Ticket 48224, Sun 18 Oct, 10:00 to 12:00. Sunday.
2.0 hours
472.00
944.00
Return ocean freight, 
Chicago to Genoa
Midway Consolidators MCL-26-9083, at cost. House bill 
HXIG-2610R-01: 15.449 m3. Clause 6.
15.449 W/M
118.00
1,822.98
Return CFS handling
As above.
15.449 W/M
14.00
216.29
Return documentation
As above, per house bill.
1 bill
45.00
45.00
Halsted forwarding fee, 
return
One return house bill, HXIG-2610R-01. Clause 6.
1 bill
150.00
150.00
Total charges
19,146.01
Less deposit received (receipt no. CR-90514)
-6,000.00
Balance due USD
13,146.01
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb. W/M = weight or 
measure, the greater of tonnes and m3.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118412  |  Page 1 of 1

--- page 8 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118413
Invoice date
30 November 2026
Account
IT44017
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-02
Return: HXIG-2610R-02
Bill to
Casalgrande Forni S.p.A.
Via Statale 467 n. 92
42013 Casalgrande (RE), Italy
Attn. Amministrazione
VAT no.
IT01947720355
Event / booth
BCM Americas 2026, Chicago / S-2416
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 4 Sep: CAS-01 to 04: 8.546 + 6.723 + 2.429 
+ 1.492 = 19.190 m3. Weight 5.000 t is lower, so 1 m3 = 1 
RT. Agreement clause 3.
19.190 RT
245.00
4,701.55
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-02. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7154, Sat 17 Oct, 4 pieces: 5,000 kg x 2.20462 = 
11,023.1 lb (no scale that day), rounded up to the next 100 
lb (1 cwt).
111 cwt
112.00
12,432.00
Overtime surcharge, load-
out (CR)
Load-out LO-3312, Sat 24 Oct, 13:30; Saturday is overtime. 
Scale 10,860 lb, rounded up. 25% x 112.00 per cwt.
109 cwt
28.00
3,052.00
Rigging crew, straight time
Ticket 48226, Mon 19 Oct, 08:00 to 12:30.
4.5 hours
585.00
2,632.50
Rigging crew, overtime
Ticket 48239, Sat 24 Oct, 09:00 to 12:30. Saturday.
3.5 hours
877.50
3,071.25
Customs exam at Newark, 
share of unloading and 
reloading
US Customs random exam of the whole container, 5 
October. Newark Bay Exam Services NBX-20931, at cost: 
1,485.00, shared by RT loaded in it: 19.190 of 58.909 RT. 
1,485.00 / 58.909 = 25.2084 per RT. Agreement clause 5.
19.190 RT
25.2084
483.75
Return ocean freight, 
Chicago to Genoa
Midway Consolidators MCL-26-9083, at cost. House bill 
HXIG-2610R-02: 19.190 m3. Clause 6.
19.190 W/M
118.00
2,264.42
Return CFS handling
As above.
19.190 W/M
14.00
268.66
Return documentation
As above, per house bill.
1 bill
45.00
45.00
Halsted forwarding fee, 
return
One return house bill, HXIG-2610R-02. Clause 6.
1 bill
150.00
150.00
Total charges
28,083.86
Less deposit received (receipt no. CR-90520)
-7,000.00
Balance due USD
21,083.86
Demurrage at Newark on container TRLU8062937 is billed separately on invoice HXI-118406 of 20 November 2026.
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb. W/M = weight or 
measure, the greater of tonnes and m3.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118413  |  Page 1 of 1

--- page 9 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118414
Invoice date
30 November 2026
Account
IT44024
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-03
Return: HXIG-2610R-03
Bill to
Dolcemec S.r.l.
Via del Triumvirato 44
40132 Bologna (BO), Italy
Attn. Amministrazione
VAT no.
IT02871150378
Event / booth
BCM Americas 2026, Chicago / S-2421
Container(s)
TRLU8044173
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 2 Sep: DOL-01 to 03: 5.292 + 2.834 + 1.500 
= 9.626 m3. Weight 2.690 t is lower, so 1 m3 = 1 RT. 
Agreement clause 3.
9.626 RT
245.00
2,358.37
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-03. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7142, Tue 13 Oct, 3 pieces: scale 5,950 lb, 
rounded up to the next 100 lb (1 cwt).
60 cwt
112.00
6,720.00
Rigging crew, straight time
Ticket 48213, Wed 14 Oct, 15:00 to 18:00. 15:00 to 16:30 at 
the straight-time rate.
1.5 hours
585.00
877.50
Rigging crew, overtime
Ticket 48213, Wed 14 Oct, 15:00 to 18:00. 16:30 to 18:00 at 
the overtime rate.
1.5 hours
877.50
1,316.25
Return ocean freight, 
Chicago to Genoa
Midway Consolidators MCL-26-9083, at cost. House bill 
HXIG-2610R-03: 9.626 m3. Clause 6.
9.626 W/M
118.00
1,135.87
Return CFS handling
As above.
9.626 W/M
14.00
134.76
Return documentation
As above, per house bill.
1 bill
45.00
45.00
Halsted forwarding fee, 
return
One return house bill, HXIG-2610R-03. Clause 6.
1 bill
150.00
150.00
Total charges
11,720.48
Less deposit received (receipt no. CR-90523, paid by Alimec Holding S.p.A.)
-4,000.00
Balance due USD
7,720.48
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb. W/M = weight or 
measure, the greater of tonnes and m3.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118414  |  Page 1 of 1

--- page 10 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118415
Invoice date
30 November 2026
Account
IT44031
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-04
Bill to
Fredda Linea S.r.l.
Strada della Romagna 211
61121 Pesaro (PU), Italy
Attn. Amministrazione
VAT no.
IT02240970416
Event / booth
BCM Americas 2026, Chicago / S-2427
Container(s)
TRLU8044173
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 2 Sep: FRE-01 to 03: 8.724 + 2.233 + 1.020 
= 11.977 m3. Weight 2.775 t is lower, so 1 m3 = 1 RT. 
Agreement clause 3.
11.977 RT
245.00
2,934.37
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-04. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7143, Tue 13 Oct, 3 pieces: scale 6,155 lb, 
rounded up to the next 100 lb (1 cwt).
62 cwt
112.00
6,944.00
Forklift 15,000 lb, straight 
time
Ticket 48212, Wed 14 Oct, 13:00 to 14:30.
1.5 hours
318.00
477.00
Total charges
9,338.10
Less deposit received (receipt no. CR-90523, paid by Alimec Holding S.p.A.)
-4,500.00
Balance due USD
4,838.10
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118415  |  Page 1 of 1

--- page 11 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118416
Invoice date
30 November 2026
Account
IT44038
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-05
Return: HXIG-2610R-05
Bill to
Incarto Rapido S.r.l.
Via Zanardi 377
40131 Bologna (BO), Italy
Attn. Amministrazione
VAT no.
IT03027710373
Event / booth
BCM Americas 2026, Chicago / S-2433
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 4 Sep: INC-01 to 03: 6.138 + 1.558 + 0.749 = 
8.445 m3. Weight 2.041 t is lower, so 1 m3 = 1 RT. 
Agreement clause 3.
8.445 RT
245.00
2,069.03
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-05. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7155, Sat 17 Oct, 3 pieces: 2,041 kg x 2.20462 = 
4,499.6 lb (no scale that day), rounded up to the next 100 lb 
(1 cwt).
45 cwt
112.00
5,040.00
Overtime surcharge, load-
out (CR)
Load-out LO-3314, Fri 23 Oct, 18:40; after 16:30 is overtime. 
Scale 3,920 lb, rounded up. 25% x 112.00 per cwt.
40 cwt
28.00
1,120.00
Forklift 5,000 lb, straight 
time
Ticket 48227, Mon 19 Oct, 08:30 to 10:00.
1.5 hours
236.00
354.00
Forklift 5,000 lb, overtime
Ticket 48237, Fri 23 Oct, 17:00 to 18:30. After 16:30.
1.5 hours
354.00
531.00
Customs exam at Newark, 
share of unloading and 
reloading
US Customs random exam of the whole container, 5 
October. Newark Bay Exam Services NBX-20931, at cost: 
1,485.00, shared by RT loaded in it: 8.445 of 58.909 RT. 
1,485.00 / 58.909 = 25.2084 per RT. Agreement clause 5.
8.445 RT
25.2084
212.88
Return ocean freight, 
Chicago to Genoa
Midway Consolidators MCL-26-9083, at cost. House bill 
HXIG-2610R-05: 7.696 m3. Clause 6.
7.696 W/M
118.00
908.13
Return CFS handling
As above.
7.696 W/M
14.00
107.74
Return documentation
As above, per house bill.
1 bill
45.00
45.00
Halsted forwarding fee, 
return
One return house bill, HXIG-2610R-05. Clause 6.
1 bill
150.00
150.00
Total charges
9,520.51
Less deposit received (receipt no. CR-90526)
-3,000.00
Balance due USD
6,520.51
Demurrage at Newark on container TRLU8062937 is billed separately on invoice HXI-118407 of 20 November 2026.
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb. W/M = weight or 
measure, the greater of tonnes and m3.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118416  |  Page 1 of 1

--- page 12 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118417
Invoice date
30 November 2026
Account
IT44045
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-06
Bill to
Lamberti & Zorzi S.n.c.
Via Vecchia Ferriera 60
36100 Vicenza (VI), Italy
Attn. Amministrazione
VAT no.
IT02614470241
Event / booth
BCM Americas 2026, Chicago / S-2438
Container(s)
TRLU8044173
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 2 Sep: LAM-01 to 02: 2.391 + 1.688 = 4.079 
m3. Weight 0.930 t is lower, so 1 m3 = 1 RT. Agreement 
clause 3.
4.079 RT
245.00
999.36
Less: part paid by CITDO
Clause 8: 245.00 on all 4.079 RT = 999.36, reduced by 
15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
4.079 RT
-197.0443
-803.74
US customs entry
One inbound house bill, HXIG-2609-06. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7144, Tue 13 Oct, 2 pieces: scale 2,070 lb, 
rounded up to the next 100 lb (1 cwt).
21 cwt
112.00
2,352.00
Total charges
2,712.62
Less deposit received (receipt no. CR-90529)
-1,200.00
Balance due USD
1,512.62
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118417  |  Page 1 of 1

--- page 13 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118418
Invoice date
30 November 2026
Account
IT44052
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-07
Return: HXIG-2610R-07
Bill to
Modulpan S.p.A.
Via Lisbona 9
35127 Padova (PD), Italy
Attn. Amministrazione
VAT no.
IT00954310283
Event / booth
BCM Americas 2026, Chicago / S-2504
Container(s)
TRLU8044173
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 2 Sep and 4 Sep: MOD-01 to 04: 8.856 + 
3.159 + 4.732 + 2.475 = 19.222 m3. Weight 5.278 t is lower, 
so 1 m3 = 1 RT. Agreement clause 3.
19.222 RT
245.00
4,709.39
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-07. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7145, Tue 13 Oct, 2 pieces: scale 7,365 lb, 
rounded up to the next 100 lb (1 cwt).
74 cwt
112.00
8,288.00
Material handling, crated or 
skidded (CR)
Receipt DR-7156, Sat 17 Oct, 2 pieces: 1,928 kg x 2.20462 = 
4,250.5 lb (no scale that day), rounded up to the next 100 lb 
(1 cwt).
43 cwt
112.00
4,816.00
Rigging crew, straight time
Ticket 48230, Mon 19 Oct, 13:00 to 16:30.
3.5 hours
585.00
2,047.50
Customs exam at Newark, 
share of unloading and 
reloading
US Customs random exam of the whole container, 5 
October. Newark Bay Exam Services NBX-20931, at cost: 
1,485.00, shared by RT loaded in it: 7.207 of 58.909 RT. 
1,485.00 / 58.909 = 25.2084 per RT. Agreement clause 5.
7.207 RT
25.2084
181.68
Return ocean freight, 
Chicago to Genoa
Midway Consolidators MCL-26-9083, at cost. House bill 
HXIG-2610R-07: 19.222 m3. Clause 6.
19.222 W/M
118.00
2,268.20
Return CFS handling
As above.
19.222 W/M
14.00
269.11
Return documentation
As above, per house bill.
1 bill
45.00
45.00
Halsted forwarding fee, 
return
One return house bill, HXIG-2610R-07. Clause 6.
1 bill
150.00
150.00
Total charges
21,757.61
Less deposit received (receipts no. CR-90532, 3,500.00 and CR-90556, 3,000.00)
-6,500.00
Balance due USD
15,257.61
Demurrage at Newark on container TRLU8062937 is billed separately on invoice HXI-118408 of 20 November 2026.
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb. W/M = weight or 
measure, the greater of tonnes and m3.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118418  |  Page 1 of 1

--- page 14 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118419
Invoice date
30 November 2026
Account
IT44059
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-08
Bill to
Nastri Tre Torri S.r.l.
Via Cristoforo Colombo 26
40131 Bologna (BO), Italy
Attn. Amministrazione
VAT no.
IT03390220372
Event / booth
BCM Americas 2026, Chicago / S-2512
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 4 Sep: NAS-01 to 02: 4.499 + 2.434 = 6.933 
m3. Weight 1.646 t is lower, so 1 m3 = 1 RT. Agreement 
clause 3.
6.933 RT
245.00
1,698.59
Less: part paid by CITDO
Clause 8: 245.00 on the first 6.000 RT = 1,470.00, reduced 
by 15,000.00 / 18,650.63 to stay within CITDO's limit = 
197.0443 per RT.
6.000 RT
-197.0443
-1,182.27
US customs entry
One inbound house bill, HXIG-2609-08. Agreement clause 4.
1 bill
165.00
165.00
Material handling, crated or 
skidded (CR)
Receipt DR-7157, Sat 17 Oct, 2 pieces: 1,646 kg x 2.20462 = 
3,628.8 lb (no scale that day), rounded up to the next 100 lb 
(1 cwt).
37 cwt
112.00
4,144.00
Forklift 5,000 lb, straight 
time
Ticket 48232, Mon 19 Oct, 14:00 to 15:30.
1.5 hours
236.00
354.00
Customs exam at Newark, 
share of unloading and 
reloading
US Customs random exam of the whole container, 5 
October. Newark Bay Exam Services NBX-20931, at cost: 
1,485.00, shared by RT loaded in it: 6.933 of 58.909 RT. 
1,485.00 / 58.909 = 25.2084 per RT. Agreement clause 5.
6.933 RT
25.2084
174.77
Total charges
5,354.09
Less deposit received (receipt no. CR-90535)
-2,200.00
Balance due USD
3,154.09
Demurrage at Newark on container TRLU8062937 is billed separately on invoice HXI-118409 of 20 November 2026.
Agreement: HXI-NRA-26-0417. Show services are at the published BCM Americas 2026 Exhibitor Services Rates (clause 7). Material handling covers 
receiving at the dock, delivery to the booth, storage of empty crates and reloading at close of show. RT = revenue ton. cwt = 100 lb.
Pay by wire in US dollars, all bank charges for the remitter: Prairie State Bank, Chicago, ABA 071555018, SWIFT PSBKUS44, account 
4410 226 718, Halsted Exposition Group, Inc. Quote the invoice number.
Terms: 30 days from invoice date.
Questions about this invoice: International Freight Billing, intl.billing@halstedexpo.com, 312-555-0147. What to send us with a query: 
www.halstedexpo.com/freight/invoice-help
Invoice HXI-118419  |  Page 1 of 1

--- page 15 of 24 ---
HALSTED EXPOSITION GROUP, INC.
International Freight | 1450 West Pershing Road, Chicago, IL 60609 | FMC OTI No. 021847NF | EIN 36-5550142
INVOICE
Invoice no.
HXI-118420
Invoice date
30 November 2026
Account
IT44066
Due date
30 December 2026
Job
HXI-26-0417
House bill
HXIG-2609-09
Bill to
Pesatura Adige S.r.l.
Via Innsbruck 31
38121 Trento (TN), Italy
Attn. Amministrazione
VAT no.
IT01893060226
Event / booth
BCM Americas 2026, Chicago / S-2517
Container(s)
TRLU8062937
Description
Basis
Quantity
Rate USD
Amount USD
Inbound freight, Genoa CFS 
to show dock
Genoa CFS tally, 4 Sep: PES-01 to 02: 2.426 + 1.267 = 3.693 
m3. Weight 1.087 t is lower, so 1 m3 = 1 RT. Agreement 
clause 3.
3.693 RT
245.00
904.79
Less: part paid by CITDO

… (the rest is in the original file)
```
