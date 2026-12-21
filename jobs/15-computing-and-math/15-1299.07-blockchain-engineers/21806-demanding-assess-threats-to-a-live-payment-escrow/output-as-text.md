# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exposure-Workbook-LoadEscrow.xlsx

[Open the file](output/Exposure-Workbook-LoadEscrow.xlsx) · Excel workbook, 34 KB

**Sheet: Exposure**

| Dollars at risk at block 44664127, by mill, for each person or key |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base, April 13, 2026, 6:00 pm EDT. Each line is what that one person or key could take alone, with no delay, from the escrow and from mill wallets. Lines overlap, so they do not add up. Having access is not a sign of intent. |   |   |   |   |   |   |   |   |   |   |   |
| Person or key | Nine Mile Lumber Co. | Machias Stream Stud LLC | Upper Valley Fiber Co. | Soldier Pond Cedar Works | Portage Veneer Inc. | Big Machias Pellet LLC | Holdbacks and fees | Total | More than anyone can already take | Times the \$150,000 reserve | How |
| By key |   |   |   |   |   |   |   |   |   |   |   |
| Anyone at all, no key needed | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | topUp(), then settleBatch() with two blank signatures. |
| K-01, deployer key | 520539 | 153145 | 649087 | 31085.7 | 292566 | 168515 | 33152.6 | 1,848,090.48 | 1,199,003.47 | 12.3206 | Grants itself the upgrade role, skips the timelock, replaces the code. Upgrades v1.0 and uses its old approvals. |
| Envelope 1 seed (K-02 and K-03) | 520539 | 102405 | 649087 | 31085.7 | 77066 | 12480.9 | 0 | 1,392,664.15 | 743577 | 9.2844 | Two of three Safe signatures. setSeat() on any panel, then a forged ticket. |
| Relayer recovery phrase (K-05 and K-17) | 0 | 102405 | 649087 | 31085.7 | 0 | 12480.9 | 0 | 795059 | 145972 | 5.3004 | Seat 2 everywhere, plus seat 1 at Soldier Pond or an open seat 1. |
| K-04, Reggie's Trezor | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | Own seed, one Safe key only |
| K-13, Machias Stream seat 0 | 0 | 102405 | 649087 | 0 | 0 | 0 | 0 | 751492 | 102405 | 5.0099 | Seat 1 is open, so one signature is enough |
| K-21, Big Machias seat 0 | 0 | 0 | 649087 | 0 | 0 | 12480.9 | 0 | 661568 | 12480.9 | 4.4105 | Seat 1 is open, so one signature is enough |
| K-11, Nine Mile seat 0 | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | One of two needed |
| K-12, Nine Mile seat 1 | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | One of two needed |
| K-16, Soldier Pond seat 0 | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | One of two needed |
| K-18, Portage seat 0 | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | One of two needed |
| K-20, Portage seat 1 | 0 | 0 | 649087 | 0 | 0 | 0 | 0 | 649087 | 0 | 4.3272 | One of two needed |
| By person (one person, every key they can reach) |   |   |   |   |   |   |   |   |   |   |   |
| Dakota Ortega | 520539 | 153145 | 649087 | 31085.7 | 292566 | 168515 | 33152.6 | 1,848,090.48 | 1,199,003.47 | 12.3206 | Deployer keystore, repo admin, sudo on SRV-01 |
| Linh Lee (left February 27) | 520539 | 153145 | 649087 | 31085.7 | 292566 | 168515 | 33152.6 | 1,848,090.48 | 1,199,003.47 | 12.3206 | llee-dev still has write access, so a workflow can read DEPLOYER\_PK; SRV-01 key still authorized; drive password unchanged since November |
| Stephanie Shaw | 520539 | 153145 | 649087 | 31085.7 | 292566 | 168515 | 33152.6 | 1,848,090.48 | 1,199,003.47 | 12.3206 | LGR-1 holds both Safe accounts; repo admin; shared drive |
| Nicole Gilbert | 520539 | 102405 | 649087 | 31085.7 | 77066 | 12480.9 | 0 | 1,392,664.15 | 743577 | 9.2844 | LGR-2 holds both Safe accounts; shared drive |
| Reggie Walsh | 0 | 102405 | 649087 | 31085.7 | 0 | 12480.9 | 0 | 795059 | 145972 | 5.3004 | Trezor; shared drive |
| Tammy Brooks | 0 | 102405 | 649087 | 31085.7 | 0 | 12480.9 | 0 | 795059 | 145972 | 5.3004 | Front counter login; shared drive; signs for K-17 |
| Not proven: seat 0 signers, if the relayer signs on the scale house email alone |   |   |   |   |   |   |   |   |   |   |   |
| Nine Mile yard scaler (K-11) | 520539 | 0 | 649087 | 0 | 0 | 0 | 0 | 1,169,626.46 | 520539 | 7.7975 | If the relayer signs seat 2 on the email count alone |
| Machias Stream scale house lead (K-13) | 0 | 102405 | 649087 | 0 | 0 | 0 | 0 | 751492 | 102405 | 5.0099 | If the relayer signs seat 2 on the email count alone |
| Portage log buyer (K-18) | 0 | 0 | 649087 | 0 | 77066 | 0 | 0 | 726153 | 77066 | 4.841 | If the relayer signs seat 2 on the email count alone |
| Big Machias fuel yard manager (K-21) | 0 | 0 | 649087 | 0 | 0 | 12480.9 | 0 | 661568 | 12480.9 | 4.4105 | If the relayer signs seat 2 on the email count alone |
| Two related figures |   |   |   |   |   |   |   |   |   |   |   |
| Envelope 1 seed, if an upgrade is left to run for three days |   |   |   |   |   |   | 33152.6 | 1,425,816.77 |   | 9.5054 | Adds holdbacks and fees through a timelock upgrade. Visible on the timelock for three days. |
| Frozen, not taken, if the April 16 upgrade runs |   |   |   |   |   |   |   | 340008 |   | 2.2667 | PR 61 shifts the storage layout. Out of reach for at least three days, until a second upgrade. |
| Limits. Nine Mile and Portage need two keys from different places for a forged ticket, so a single seat holder shows only the Upper Valley amount. Whether other staff can open BUILD-02 and the office password manager (K-01), or the office safe (envelopes 1 and 3), is not in the register; if they … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: every number typed by hand is on this sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue on yellow is an input. State is Base block 44664127, April 13, 2026, 6:00 pm EDT. USDC amounts are raw units (6 decimals), as the snapshot records them. To see what a fix does, save a copy and change a seat, a flag or an allowance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract and loan terms | Value | Source |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract USDC balance, raw | 340008270001 | snapshot usdcBalanceOf |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Holdback total, raw | 31240180000 | snapshot holdbackTotal |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fees accrued, raw | 1912440000 | snapshot feesAccrued |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Daily cap per mill, raw | 60000000000 | snapshot dailyCap |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fee, basis points | 35 | snapshot feeBps |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Holdback, share of gross | 0.02 | season plan, Forecast A12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Signatures required per ticket | 2 | AttestorPanels.sol line 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Safe signatures required | 2 | snapshot safe.threshold |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deployer (K-01) still holds DEFAULT\_ADMIN\_ROLE on LoadEscrow (1 yes, 0 no) | 1 | export, Dec 12, 2025: renounceRole failed, no later attempt |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deployer (K-01) still owns LoadEscrow v1.0 (1 yes, 0 no) | 1 | snapshot loadEscrowV10.owner |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss reserve and section 6.4 ceiling, USD | 150000 | Murray email, April 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit in force, USD | 400000 | Murray email, April 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit requested, USD | 1500000 | Murray email, April 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit supported for May 18, USD | 150000 | this assessment |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mill | Wallet address | Escrow balance, raw | Wallet USDC, raw | Approval to LoadEscrow left, raw | Approval to v1.0 left, raw | Active (1/0) | Seat 0, mill | Seat 1, independent | Seat 2, desk | Deposited, raw | Settled, raw | Withdrawn, raw | Deposits and top-ups in export, raw |   |   |
| Nine Mile Lumber Co. | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | 118420550000 | 402118900000 | 1.15792089237316e+77 | 1.15792089237316e+77 | 1 | K-11 | K-12 | K-05 | 1485000000000 | 1321579450000 | 45000000000 | 1485000000000 |   |   |
| Machias Stream Stud LLC | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | 64905100000 | 88240000000 | 37500000000 | 1.15792089237316e+77 | 1 | K-13 | open | K-05 | 562500000000 | 497594900000 | 0 | 562500000000 |   |   |
| Upper Valley Fiber Co. | 0xC20178A431914956eDd6F3a99A4Cae43C15ED949 | 37212680001 | 611874329999 | 1.15792089237316e+77 | 0 | 1 | open | open | K-05 | 670000000001 | 632787320000 | 0 | 670000000001 |   |   |
| Soldier Pond Cedar Works | 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | 21770400000 | 9315270000 | 1.15792089237316e+77 | 1.15792089237316e+77 | 1 | K-16 | K-17 | K-05 | 150000000000 | 122029600000 | 6200000000 | 150000000000 |   |   |
| Portage Veneer Inc. | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | 52066000000 | 240500000000 | 25000000000 | 1.15792089237316e+77 | 1 | K-18 | K-20 | K-05 | 475000000000 | 410434000000 | 12500000000 | 475000000000 |   |   |
| Big Machias Pellet LLC | 0xe566ab74baaab7cc858eb6596292099e1D1a8e2f | 12480920000 | 156033710000 | 0 | 1.15792089237316e+77 | 1 | K-21 | open | K-05 | 140000000000 | 127519080000 | 0 | 140000000000 |   |   |
| Seats: a key ID from the register, "open" for a seat holding the zero address, or "locked" for an address nobody has a key to. Seats come from replaying openPanel, setSeat and clearSeat in the export, because the snapshot tool skipped panelOf. Confirm with panelOf(mill). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Who can use which key (1 = the files show they can use it alone) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person or key | K-01 | K-02 | K-03 | K-04 | K-05 | K-17 | K-11 | K-12 | K-13 | K-16 | K-18 | K-20 | K-21 | Relayer signs seat 2 after own seat 0 (1/0) | Basis |
| Anyone at all, no key needed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Upper Valley has two open seats |
| K-01, deployer key | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | BUILD-02 keystore; GitHub secret DEPLOYER\_PK |
| Envelope 1 seed (K-02 and K-03) | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Same master fingerprint 5d0c91e7. Either Ledger alone, or the envelope |
| Relayer recovery phrase (K-05 and K-17) | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Same master fingerprint b82f4410. SRV-01 disk, nightly cloud copy, envelope 3 |
| K-04, Reggie's Trezor | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Own seed, one Safe key only |
| K-13, Machias Stream seat 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Seat 1 is open, so one signature is enough |
| K-21, Big Machias seat 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Seat 1 is open, so one signature is enough |
| K-11, Nine Mile seat 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | One of two needed |
| K-12, Nine Mile seat 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | One of two needed |
| K-16, Soldier Pond seat 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | One of two needed |
| K-18, Portage seat 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | One of two needed |
| K-20, Portage seat 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | One of two needed |
| Dakota Ortega | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Deployer keystore, repo admin, sudo on SRV-01 |
| Linh Lee (left February 27) | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | llee-dev still has write access, so a workflow can read DEPLOYER\_PK; SRV-01 key still authorized; drive password unchanged since November |
| Stephanie Shaw | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LGR-1 holds both Safe accounts; repo admin; shared drive |
| Nicole Gilbert | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LGR-2 holds both Safe accounts; shared drive |
| Reggie Walsh | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Trezor; shared drive |
| Tammy Brooks | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Front counter login; shared drive; signs for K-17 |
| Nine Mile yard scaler (K-11) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | If the relayer signs seat 2 on the email count alone |
| Machias Stream scale house lead (K-13) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | If the relayer signs seat 2 on the email count alone |
| Portage log buyer (K-18) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | If the relayer signs seat 2 on the email count alone |
| Big Machias fuel yard manager (K-21) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | If the relayer signs seat 2 on the email count alone |
| Expected gross ticket value by week, USD (season plan draft 3, April 9) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Nine Mile Lumber Co. | Machias Stream Stud LLC | Upper Valley Fiber Co. | Soldier Pond Cedar Works | Portage Veneer Inc. | Big Machias Pellet LLC |   |   |   |   |   |   |   |   |   |
| 2026-05-18 | 84000 | 44000 | 70000 | 12000 | 34000 | 18000 |   |   |   |   |   |   |   |   |   |
| 2026-05-25 | 79000 | 42000 | 66000 | 11000 | 33000 | 17000 |   |   |   |   |   |   |   |   |   |
| 2026-06-01 | 90000 | 47000 | 75000 | 13000 | 37000 | 19000 |   |   |   |   |   |   |   |   |   |
| 2026-06-08 | 93000 | 49000 | 78000 | 13000 | 38000 | 20000 |   |   |   |   |   |   |   |   |   |
| 2026-06-15 | 95000 | 48000 | 80000 | 14000 | 39000 | 20000 |   |   |   |   |   |   |   |   |   |
| 2026-06-22 | 94000 | 50000 | 79000 | 14000 | 38000 | 21000 |   |   |   |   |   |   |   |   |   |
| Batches larger than the \$60,000 daily cap (transaction export) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mill | Transaction | Paid, USD | Time, UTC | settle() refused the same day for going over the cap, USD |   |   |   |   |   |   |   |   |   |   |   |
| Nine Mile Lumber Co. | 0x497ad617771117c057acef55d6acab930a45daf20fb8c4caaee898aeaf0167a8 | 84310.2 | 2026-03-12 19:52:50 | 11206.5 |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Control**

| Who controls enough to act |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: panel seats each person or key can satisfy. An open seat counts for everyone, because a blank 65-byte signature recovers to the zero address the seat holds. Right: which routes that opens. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person or key | Nine Mile seats | Machias Stream seats | Upper Valley seats | Soldier Pond seats | Portage seats | Big Machias seats | Safe keys | Deployer admin | v1.0 owner | Nine Mile: can take | Machias Stream: can take | Upper Valley: can take | Soldier Pond: can take | Portage: can take | Big Machias: can take |
| Anyone at all, no key needed | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| K-01, deployer key | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Envelope 1 seed (K-02 and K-03) | 0 | 1 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| Relayer recovery phrase (K-05 and K-17) | 1 | 2 | 3 | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| K-04, Reggie's Trezor | 0 | 1 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| K-13, Machias Stream seat 0 | 0 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| K-21, Big Machias seat 0 | 0 | 1 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| K-11, Nine Mile seat 0 | 1 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| K-12, Nine Mile seat 1 | 1 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| K-16, Soldier Pond seat 0 | 0 | 1 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| K-18, Portage seat 0 | 0 | 1 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| K-20, Portage seat 1 | 0 | 1 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Dakota Ortega | 1 | 2 | 3 | 2 | 1 | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Linh Lee (left February 27) | 1 | 2 | 3 | 2 | 1 | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Stephanie Shaw | 1 | 2 | 3 | 2 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Nicole Gilbert | 1 | 2 | 3 | 2 | 1 | 2 | 2 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| Reggie Walsh | 1 | 2 | 3 | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| Tammy Brooks | 1 | 2 | 3 | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| Nine Mile yard scaler (K-11) | 2 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Machias Stream scale house lead (K-13) | 0 | 3 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Portage log buyer (K-18) | 0 | 1 | 2 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |
| Big Machias fuel yard manager (K-21) | 0 | 1 | 2 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |

**Sheet: Dollars**

| What each route can reach, by mill |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| topUp() lets anyone move a mill's approved wallet money into its escrow balance, so a forged ticket takes both. v1.0 is the retired pilot contract; five mills never cancelled its approval. |   |   |   |   |   |   |
| USD | Escrow balance | Wallet | Wallet money LoadEscrow can pull | Wallet money v1.0 can pull | Wallet money both can pull together | Escrow plus LoadEscrow pull |
| Nine Mile Lumber Co. | 118421 | 402119 | 402119 | 402119 | 402119 | 520539 |
| Machias Stream Stud LLC | 64905.1 | 88240 | 37500 | 88240 | 88240 | 102405 |
| Upper Valley Fiber Co. | 37212.7 | 611874 | 611874 | 0 | 611874 | 649087 |
| Soldier Pond Cedar Works | 21770.4 | 9315.27 | 9315.27 | 9315.27 | 9315.27 | 31085.7 |
| Portage Veneer Inc. | 52066 | 240500 | 25000 | 240500 | 240500 | 77066 |
| Big Machias Pellet LLC | 12480.9 | 156034 | 0 | 156034 | 156034 | 12480.9 |
| Six mills | 306856 | 1,508,082.21 | 1,085,808.50 | 896208 | 1,508,082.21 | 1,392,664.15 |
| Holdbacks owed to contractors | 31240.2 |   |   |   |   |   |
| Fees not yet collected | 1912.44 |   |   |   |   |   |
| Everything in the contract | 340008 |   |   |   |   |   |
| Holdbacks cannot be split by mill from what was supplied: the snapshot gives one total and the export leaves out successful settle() calls. |   |   |   |   |   |   |

**Sheet: Limit**

| What a \$150,000 limit means for the first six weeks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The limit counts every dollar in the contract: mill balances, holdbacks and fees. Winter holdback stays until June 30 and spring holdback builds until September 30, so room for new money shrinks each week. Assumes mills have withdrawn their winter balances, fees are collected weekly, and each … |   |   |   |   |   |   |   |   |
| Week of | Gross tickets | Holdback at start | Holdback at end | Fees in the week | Room for mill balances | Fundings needed per week | Size of each funding | Highest contract total |
| 2026-05-18 | 262000 | 31240.2 | 36480.2 | 917 | 112603 | 3 | 87333.3 | 124731 |
| 2026-05-25 | 248000 | 36480.2 | 41440.2 | 868 | 107692 | 3 | 82666.7 | 124975 |
| 2026-06-01 | 281000 | 41440.2 | 47060.2 | 983.5 | 101956 | 3 | 93666.7 | 141710 |
| 2026-06-08 | 291000 | 47060.2 | 52880.2 | 1018.5 | 96101.3 | 4 | 72750 | 126649 |
| 2026-06-15 | 296000 | 52880.2 | 58800.2 | 1036 | 90163.8 | 4 | 74000 | 133836 |
| 2026-06-22 | 296000 | 58800.2 | 64720.2 | 1036 | 84243.8 | 4 | 74000 | 139756 |
| Each mill's share of one funding, USD |   |   |   |   |   |   |   |   |
| Week of | Nine Mile Lumber Co. | Machias Stream Stud LLC | Upper Valley Fiber Co. | Soldier Pond Cedar Works | Portage Veneer Inc. | Big Machias Pellet LLC | Total |   |
| 2026-05-18 | 28000 | 14700 | 23400 | 4000 | 11400 | 6000 | 87500 |   |
| 2026-05-25 | 26400 | 14000 | 22000 | 3700 | 11000 | 5700 | 82800 |   |
| 2026-06-01 | 30000 | 15700 | 25000 | 4400 | 12400 | 6400 | 93900 |   |
| 2026-06-08 | 23300 | 12300 | 19500 | 3300 | 9500 | 5000 | 72900 |   |
| 2026-06-15 | 23800 | 12000 | 20000 | 3500 | 9800 | 5000 | 74100 |   |
| 2026-06-22 | 23500 | 12500 | 19800 | 3500 | 9500 | 5300 | 74100 |   |
| The contract cannot enforce this limit. Someone has to read USDC.balanceOf(LoadEscrow) before and after each funding. |   |   |   |   |   |   |   |   |
| The \$60,000 figure against section 6.4 |   |   |   |   |   |   |   |   |
| Cap per mill per UTC day, if it covered every route | 60000 |   |   |   |   |   |   |   |
| Six mills in one UTC day | 360000 |   |   |   |   |   |   |   |
| One mill either side of 8 pm EDT, when the UTC day turns | 120000 |   |   |   |   |   |   |   |
| Mills at the cap that together pass the reserve | 3 |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks on the inputs |   |   |   |   |
|---|---|---|---|---|
| Check | This side | That side | Difference | Result |
| Mill balances + holdbacks + fees = USDC held by the contract | 340008 | 340008 | 0 | OK |
| Nine Mile Lumber Co.: deposited - settled - withdrawn = balance | 118421 | 118421 | 0 | OK |
| Machias Stream Stud LLC: deposited - settled - withdrawn = balance | 64905.1 | 64905.1 | 0 | OK |
| Upper Valley Fiber Co.: deposited - settled - withdrawn = balance | 37212.7 | 37212.7 | 0 | OK |
| Soldier Pond Cedar Works: deposited - settled - withdrawn = balance | 21770.4 | 21770.4 | 0 | OK |
| Portage Veneer Inc.: deposited - settled - withdrawn = balance | 52066 | 52066 | 0 | OK |
| Big Machias Pellet LLC: deposited - settled - withdrawn = balance | 12480.9 | 12480.9 | 0 | OK |
| Nine Mile Lumber Co.: deposits in the export = deposits on the contract | 1485000 | 1485000 | 0 | OK |
| Machias Stream Stud LLC: deposits in the export = deposits on the contract | 562500 | 562500 | 0 | OK |
| Upper Valley Fiber Co.: deposits in the export = deposits on the contract | 670000 | 670000 | 0 | OK |
| Soldier Pond Cedar Works: deposits in the export = deposits on the contract | 150000 | 150000 | 0 | OK |
| Portage Veneer Inc.: deposits in the export = deposits on the contract | 475000 | 475000 | 0 | OK |
| Big Machias Pellet LLC: deposits in the export = deposits on the contract | 140000 | 140000 | 0 | OK |
| Batches against the daily cap |   |   |   |   |
| Mill | Paid in one batch | Daily cap | Over the cap | Least paid that UTC day |
| Nine Mile Lumber Co. | 84310.2 | 60000 | 24310.2 | 133104 |
| Upper Valley Fiber Co. | 71905.6 | 60000 | 11905.6 | 71905.6 |
| settle() refused an \$11,206.48 Nine Mile ticket on March 12 for passing the cap, so more than \$48,793.52 had already been paid that day. The batch twelve minutes later added \$84,310.22. |   |   |   |   |

## Run-Sheet-LoadEscrow.docx

[Open the file](output/Run-Sheet-LoadEscrow.docx) · Word document, 44 KB

[TABLE]

| **Contract or account**   | **Address**                                | **Mill**            | **Wallet address**                         |
|---------------------------|--------------------------------------------|---------------------|--------------------------------------------|
| **LoadEscrow** (live)     | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | Nine Mile Lumber    | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b |
| **LoadEscrow v1.0** (old) | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | Machias Stream Stud | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F |
| **Timelock**              | 0xE324B976765c5148Acd13Cb381069dFFF7741Dac | Upper Valley Fiber  | 0xC20178A431914956eDd6F3a99A4Cae43C15ED949 |
| **Safe**                  | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Soldier Pond Cedar  | 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 |
| **USDC**                  | 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 | Portage Veneer      | 0x706D13727bcc8EefE7302B03573514d6c27751b6 |
| **K-01**, old deployer    | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Big Machias Pellet  | 0xe566ab74baaab7cc858eb6596292099e1D1a8e2f |
| **Lock address**\*        | 0x000000000000000000000000000000000000dEaD |                     |                                            |

\*Nobody has a key to the lock address. A locked seat cannot sign, and a blank signature no longer fills it. That mill then needs both of its other signers.

[TABLE]

[TABLE]

## Threat-Assessment-LoadEscrow.docx

[Open the file](output/Threat-Assessment-LoadEscrow.docx) · Word document, 47 KB

LoadEscrow v1.3.0 on Base, state at block 44664127 (April 13, 2026, 6:00 pm EDT). For Stephanie Shaw, April 14, 2026. Times are Eastern unless marked UTC.

| **Hold this document until run sheet steps 1 to 13 are confirmed.** It explains how to take money that can be taken today. Virginia Murray plans to send it to the committee and six treasurers the day she receives it. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 1. Answer

**No. Do not raise the limit to \$1,500,000 on May 18.** The limit I would stand behind that day is **\$150,000**, on three conditions:

- It counts every dollar in the contract: mill balances, holdbacks and uncollected fees.

- No mill leaves a standing USDC approval to either the live contract or the old v1.0 contract.

- The run sheet passes its go/no-go check (step 18) on Thursday, May 14. If it does not, the limit is zero and the season opens on ACH.

The version now live has had no outside review, and it contains a flaw that lets a stranger empty one mill's account. Until a repaired version is reviewed, I have to assume one mistake could take everything in the contract. Section 6.4 allows a loss of \$150,000, so the contract should hold no more than \$150,000. The \$400,000 limit in force today fails the same test.

**The \$60,000 per mill per day figure cannot be confirmed.** It has not been true since February 23 (section 4).

**Three things cannot wait for Friday:**

- Anyone on the internet can take **\$649,087.01** from Upper Valley Fiber now. A stranger tried the two calls it takes on Saturday night, and both worked.

- PR 61 is already scheduled. It goes live by itself on **Thursday, April 16 at 4:20 pm** and would lock up the whole contract, \$340,008.27.

- The largest threat is closed with the deployer key. Dakota has it and cannot be reached on Thursdays or Fridays.

**Do not pause the contract.** pause() does not stop the theft described in threat 4, and it does stop mills from withdrawing.

#### 2. Threats, ranked by cost

[TABLE]

Amounts overlap, so they do not add up. Rows 1 to 3 include Upper Valley's \$649,087.01. The run sheet goes by urgency: 4, 6, then 1. "Not run" means I traced the path by reading the code and did not execute it (section 9). The workbook has every figure by mill and by person. Naming someone means they have access. Nothing in the records shows that any of them misused it.

#### 3. How each one works

##### Threat 1. The deployer key was never retired

Kennebec's item A-6 told us to move the admin roles and give them up before taking real money. That was not finished. On December 12, 2025 (19:47 UTC) the deployer called renounceRole() for DEFAULT_ADMIN_ROLE but confirmed with the Safe's address instead of its own. The call failed with AccessControlBadConfirmation, and nobody tried again. No transaction ever gave that role to the Safe. The runbook says the Safe holds it and the register says K-01 is retired. Both are wrong.

- **Live contract.** K-01 calls grantRole(UPGRADER_ROLE, itself), then upgradeToAndCall(its own code). The only check is the role (LoadEscrow.sol line 258). The timelock is not involved. The new code can send out the \$340,008.27 in the contract and draw on every mill's approval.

- **v1.0.** K-01 still owns the pilot contract and can replace its code. Five mills never cancelled their unlimited approval to it, which exposes **\$896,207.88** in their wallets. Big Machias switched off its approval to the new contract in March, but its \$156,033.71 is still open through v1.0.

K-01 is in the BUILD-02 keystore and in a GitHub secret that any workflow on any branch can read. Linh's GitHub account still has write access. v1.0 was deployed from Linh's own laptop, since returned to her, so a copy of the key may be on it.

##### Threat 2. The Safe needs one secret, not two

Nicole's Ledger was set up from Stephanie's recovery sheet. Both show master fingerprint 5d0c91e7; they are accounts 0 and 1 of one phrase. Either Ledger, or the sheet in envelope 1, can produce two of the three signatures.

- **Path.** The Safe holds PANEL_ADMIN_ROLE. It puts two new signers on any panel with setSeat() (AttestorPanels.sol line 50), fills the balance with topUp(), and pays itself with settleBatch(). There is no delay, because the timelock covers only upgrades. Waiting three days for an upgrade adds the \$33,152.62 of holdbacks and fees.

**One thing to check today.** The PR 61 upgrade was scheduled on Monday, April 13 at 4:20 pm with two Safe signatures. Reggie has been at camp since the 11th with his Trezor at home, and Nicole's office days are Tuesday to Thursday. The Safe's history shows which two owners signed. If you cannot account for both, treat the Safe as stolen and have the mills cancel approvals and withdraw first.

##### Threat 3. The relayer's recovery phrase

One phrase (fingerprint b82f4410) makes the settlement desk key, which is seat 2 at every mill, and also Soldier Pond's seat 1, which Tammy set up for a scaler who has no smartphone. It sits in a plain file on SRV-01, whose disk is not encrypted. It is copied every night to a drive everyone opens with one password, unchanged since November, before Linh left.

- **Path.** At Soldier Pond the phrase signs seats 1 and 2. At Machias Stream and Big Machias it signs seat 2 and leaves a blank for open seat 1. Then topUp() and settleBatch() as in threat 4. Nine Mile and Portage need one more key from somewhere else.

##### Threat 4. Anyone can pay themselves from Upper Valley

AttestorPanels.sol line 84 counts a signature when the address it recovers matches the seat:

| if (ecrecover(digest, v, r, s) == p\[i\]) ++n; |
|------------------------------------------------|

For an invalid signature, ecrecover returns the zero address. An open seat also holds the zero address. So 65 zero bytes pass as a valid signature for any open seat. Upper Valley's seat 1 has been open since it joined on January 20, and seat 0 since its scaler retired on March 27. Two blanks make two of three. The path, from any address, in one transaction:

> 1\. topUp(Upper Valley, 611874329999), LoadEscrow.sol line 141. No role check and no pause check. Moves the mill's whole wallet into its escrow balance under its unlimited approval.
>
> 2\. settleBatch() with one ticket and three signatures: 65 zero bytes, 65 zero bytes, empty. Line 177. No pause check and no daily cap.
>
> 3\. \_settle(), lines 184–218. The mill is active, the ticket number is new, \_countValid() returns 2, and the money goes to the payees the attacker wrote in: \$37,212.68 of balance plus \$611,874.33 from the wallet.

**Someone has been looking.** On Saturday, April 11 at 11:12 pm, address 0xA075e99d70dF674f06fe8a33CbAEc894814B295D called settleBatch() with nothing in it. Two minutes later it topped up Upper Valley by \$0.000001. Both succeeded. The address appears nowhere else in the export and is not one of the 17 outside addresses that call releaseHoldback(). This looks like a test of steps 1 and 2. I cannot prove intent. Its funding source and other activity on Basescan might, but do not wait for that.

##### Threat 5. Seat 2 may follow the scale house email (not proven)

The register says the relayer signs seat 2 automatically once the count matches the scale house email. The runbook says the desk checks first. If the register is right, whoever signs seat 0 and can send that email gets both signatures for any payee they name: \$520,539.45 at Nine Mile, \$102,405.10 at Machias Stream, \$77,066.00 at Portage, \$12,480.92 at Big Machias. The relayer's code was not supplied. Reading what it checks about sender, payees and amount would settle this. Step 15 closes it either way, because Tammy will sign seat 2 on a separate device.

##### Threat 7. One signature is enough at Machias Stream and Big Machias

Seat 1 at Machias Stream has been open since February 18. Seat 1 at Big Machias was never filled: on February 5 the Safe was given the fuel yard manager's own seat 0 address, so the call failed with SeatTaken. At both mills the seat 0 signer plus a blank makes two. (Threat 6 is section 5.)

#### 4. The daily cap, the pause and section 6.4

The cap is checked only in settle() (lines 168–174). settleBatch(), added on February 23, goes straight to \_settle(): no cap, no count toward the day, no pause.

- **We have already gone past it ourselves.** On March 12 settle() refused an \$11,206.48 Nine Mile ticket because it would pass the cap. Twelve minutes later the relayer paid \$84,310.22 for Nine Mile in a batch. More than \$133,103 left that mill's balance in one UTC day. On March 18 a batch paid \$71,905.60 for Upper Valley.

- **It never covered** the admin keys or money in mill wallets.

- **Even working as described, it does not meet section 6.4.** Three mills at the cap lose \$180,000 in a day and six lose \$360,000. The day turns at 8 pm EDT, so one mill can lose \$120,000 within minutes (Kennebec A-5).

Wording you can give Virginia: "Losses are not capped at \$60,000 per mill per day. The cap has not covered batch payments since February 23, 2026, and it never covered the administrative keys or money in mill wallets."

**The pause has the same gap.** It stops settle(), deposit() and withdraw(). It does not stop settleBatch() or topUp(). Runbook section 8 says to pause first, which would trap the mills' money and leave the thief's route open. setMillActive(mill, false) is the right brake: it blocks every ticket, deposit and top-up for that mill and leaves withdraw() and holdback release working.

#### 5. PR 61 (threat 6)

**Cancel it before 4:20 pm Thursday and do not deploy it.** The idea is sound, but the new variable is in the wrong place. PR 61 adds it at the end of AttestorPanels, and LoadEscrow's own variables are stored straight after that. "Nothing existing moves" is true of that file but not of the contract. Everything in LoadEscrow shifts by one slot. The raw storage in the snapshot confirms today's layout:

| **Slot** | **Holds today**         | **After PR 61 the contract reads it as** | **Effect**                                     |
|----------|-------------------------|------------------------------------------|------------------------------------------------|
| 1        | USDC address, 35 bp fee | Voided tickets                           | Address and fee lost from view                 |
| 2        | Daily cap, 60000000000  | USDC address 0x…0dF8475800               | No token at that address. Every transfer fails |
| 3        | Fee wallet address      | Daily cap                                | An enormous number, so no cap                  |
| 4        | Mill accounts           | Fee wallet                               | Zero address                                   |
| 5        | Used tickets            | Mill accounts                            | Every mill shows zero balance, inactive        |
| 6, 7     | Daily totals; holdbacks | Used tickets; daily totals               | Paid tickets look unpaid                       |
| 8, 9     | Holdback total; fees    | Holdbacks; holdback total                | Every holdback shows empty                     |

Deposits, withdrawals, tickets and holdback releases would all fail. The money would still be there. Upgrading back to v1.3.0 recovers it, three days later at the earliest. Nobody should call setDailyCap() in between, because it would overwrite the fee wallet.

- **Stopping the relayer's hourly job is not enough.** The timelock lets anyone execute an upgrade that is ready. Only cancel() stops it.

- **CI passed because it did not look.** The one test that would catch this, testFork_UpgradeKeepsBalances, is an unfinished stub. It was skipped, and the run still shows green. Dakota wrote the change and also approved publishing it.

- **The right fix** puts the mapping in LoadEscrow after feesAccrued and cuts \_\_gap from 40 to 39. A-3 is a low finding. Leave it open until the next reviewed release. PR 61 closes none of the threats in section 2.

#### 6. What the Kennebec review and the tests cover

Kennebec reviewed v1.1.0 in November. Its conclusion rests on statements that are no longer true of the live contract:

| **Kennebec relied on**                                           | **Live v1.3.0**                            |
|------------------------------------------------------------------|--------------------------------------------|
| A panel needs three different, non-zero signers                  | Seat 1 may be left empty (v1.2.0)          |
| setSeat() cannot remove a signer                                 | clearSeat() leaves the seat empty (v1.2.0) |
| Tickets are paid only through settle(), capped and pausable      | settleBatch() is neither (v1.3.0)          |
| Money enters only when the mill calls deposit()                  | Anyone can call topUp() (v1.2.0)           |
| Admin roles moved to the Safe and timelock, then renounced (A-6) | Not finished (threat 1)                    |

The tests pass, 28 of 28 that ran, with 97.6% of lines covered. They miss every threat above:

- test_ClearSeat sends empty bytes for the open seat, never 65 zero bytes. test_OpenPanelWithoutIndependent never tries to pay a ticket.

- test_SettleBatch pays \$6,000, well under the cap. No test sends a batch over the cap or while paused.

- test_PauseStopsSettleAndWithdraw does not try settleBatch() or topUp().

- test_TopUp calls from an address with no role and expects it to work.

#### 7. What is left at \$150,000, and what it would take to go higher

Once the run sheet is done, this is the most one event could still cost:

| **Event**                                                                | **At \$150,000, run sheet done**                                             |
|--------------------------------------------------------------------------|------------------------------------------------------------------------------|
| A stranger, or one mill signer, forges a ticket                          | Nothing. No seat is empty, and every ticket needs two people's signatures    |
| The old deployer key, the relayer phrase or the v1.0 contract is misused | No mill money. They hold no role or seat, and no approval is left to draw on |
| One Safe owner's device or recovery sheet is stolen                      | Nothing. Two separate phrases are needed                                     |
| A flaw nobody has found yet, or two Safe owners acting together          | Everything in the contract: up to \$150,000, equal to the reserve            |

**Going higher** takes a new release, reviewed at a frozen commit, that does all of this: rejects a zero recovered address; puts settleBatch() under the pause and the cap; adds a contract-wide daily cap of \$150,000 or less across every payment route; restricts or removes topUp(); refuses to leave a seat empty on an active mill; places PR 61's variable correctly; and runs a real upgrade test against live state. Changes to panels and roles should also wait long enough for mills to withdraw.

Kennebec can start on Monday, May 11 if the code is frozen by then. Ten business days end on May 22, or May 26 if they count from the day after receipt (May 25 is Memorial Day). The timelock adds three days. A clean report means the last week of May. One change restarts the ten days and means mid-June. **No version of this is ready by May 18.**

Even then, a flaw in reviewed code is not limited by the cap written in that same code. The committee would have to accept that or ask for a larger reserve. I would ask it for a new date once Kennebec's report is in hand.

**What \$150,000 means for the yard.** The plan expects \$262,000 to \$296,000 of tickets a week. Mills would fund three times a week through the week of June 1 and four times a week after that (workbook, Limit sheet). ACH can carry about \$60,000 a business day. That covers every planned week except Memorial Day week: \$240,000 against \$248,000.

#### 8. Checked and ruled out

**Scanner.** Run 418 lists 16 Slither results and all were triaged as harmless. I disagree with one, and it is the only one rated High.

| **Result**                                      | **CI note**    | **My finding**                                                                                                                                                     |
|-------------------------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01 arbitrary-send-erc20 (High)                  | False positive | **Real.** topUp() lets anyone pull a mill's wallet into its balance. Harmless alone; with a forged ticket it adds up to \$1,085,808.50 of wallet money to the loss |
| 02 reentrancy (Medium)                          | False positive | Agree. Both callers are nonReentrant and USDC makes no callbacks                                                                                                   |
| 04, 05 strict equality, unset variable (Medium) | False positive | Agree. An existence check, and a sum that starts at zero                                                                                                           |
| 06 fee wallet zero-check                        | Accepted       | Agree. Set once; the snapshot shows the right address                                                                                                              |
| 07 calls in a loop                              | Accepted       | Agree. A payee blocked by Circle stops its batch. Delay, no loss                                                                                                   |
| 03, 08–10 event order, timestamps               | Accepted       | Agree. Nothing turns on seconds                                                                                                                                    |
| 11–16 informational                             | Ignored        | Agree. No effect on security                                                                                                                                       |

Slither reported neither the open-seat flaw nor the missing cap and pause. A clean scan says nothing about them.

**Also ruled out:**

- **Replay.** Ticket numbers work once. The signed data includes the chain and the contract address. High-s signatures (A-4) cannot pay twice.

- **One signer counted twice, or a removed scaler still counting.** Neither works. K-14, K-15 and K-19 lost their power when their seats were cleared. The empty seat is the problem.

- **Strangers releasing holdbacks.** 49 releases came from outside addresses. Each can go only to the recorded payee. Four early tries failed as they should. A forged ticket cannot reach another ticket's holdback.

- **Taking over setup.** initialize() ran in the same transaction that created the proxy and is disabled on the implementation.

- **Ticket arithmetic.** Shares must add up (A-1) and holdback records are deleted before payment (A-2). Both fixes are still in place.

- **Timelock and Safe settings.** The timelock has no outside admin and the Safe is the only proposer. The Safe has no modules or guard. I recomputed all three operation ids and they match.

- **Other approvals and wallets.** Both Permit2 approvals are at zero. The relayer gas wallet (K-06) has no role. Every address in the files has a valid checksum, with no lookalikes.

- **Missing money.** Deposits less tickets less withdrawals equal the balance at all six mills. Balances, holdbacks and fees equal the contract's USDC to the last unit.

#### 9. What I could not confirm

| **Open question**                                                                                                                  | **What would settle it**                                                   |
|------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Roles and panels. The snapshot tool skipped both, so I rebuilt them from the export                                                | Read hasRole() and panelOf() on the live contract. The run sheet does this |
| I traced the code by reading. I had no compiler or chain access, so the blank-signature payment and the PR 61 upgrade were not run | Run both on a fork of Base at block 44664127. Do steps 1 and 2 first       |
| Whether the source supplied is what is running at 0x3b686a21…7c65                                                                  | Compile v1.3.0 and compare it with the deployed code (step 14)             |
| What else v1.0 can do. Its source was not supplied                                                                                 | Its source. Cancelling approvals protects the mills regardless             |
| The Safe has used 26 transaction numbers; the export shows 22 successful Safe calls                                                | The Safe's own history. Look at the ones not aimed at our contracts        |
| Who can open the office safe and the office password manager. If others can, they belong in rows 1 to 3                            | You or Nicole                                                              |
| Aroostook Scaling's contract ended at Machias Stream on February 18. It still holds seat 1 at Nine Mile                            | Ask Nine Mile (step 16)                                                    |
| Anything since 6:00 pm on April 13                                                                                                 | The check at the top of the run sheet                                      |
