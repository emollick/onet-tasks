Thomas,

March is worked out in all three coins, and the new code gives January and February back exactly, to the byte. I also worked out March a second way with a separate script, and every line matched.

| | Bitcoin | Litecoin | Dogecoin |
|---|---|---|---|
| To pay now | 9.36886536 | 12.02103514 | 42,618.13 |
| Held, no usable address | none | none | 16,304.20 |
| Carried, under the minimum | none | 0.31842560 | none |

**Before anything is paid**
1. **The March 19 Dogecoin block is good.** Only the Litecoin block was orphaned. Please have Gloria reverse the write-off. The block is worth 10,011.36 DOGE and is in the figures above.
2. **Two members need to send a Dogecoin address.** Two Forks Digital gave us its Litecoin address instead, and Verden Wellsite Power gave none. Both balances are on hold.
3. **Gloria should check that her wallet import keeps the coins apart.** This is the first settlement file with more than one coin in it.

**For the board**
- **Host shares:** the old program took the Host Share before the Pool Fee, but the Agreement says after. From December to February that moved 0.0248 BTC from members to hosts, and earlier months are probably the same. Those months are final unless the board votes to reopen them, so I changed nothing in them.

**Nobody should run the old settle.py for March.** It would pay 12.40 BTC. The member portal runs on a copy of it, so its March page may be wrong until Sandstone Web takes the new folder, including `pool/`.

**What I assumed**
- Amendment 2 is in force, though my copy is unsigned.
- Dogecoin rewards need 240 confirmations before they can be spent.
- The Scrypt share log counts difficulty in units 65,536 times smaller than the nodes do. I checked that against each site's nameplate.

The other points are in the note, with March by payee.

**For Noah:** start with `CODE.txt` in the zip. The March file is not in the live folder there, because March isn't closed until you say so. Running `python3 settle.py 2026-03 --write` makes the same file I'm sending. I tested on Python 3.13, not the 3.12 on your server, so he should run `python3 -m unittest` there first.

Files are in output/:
- washita_settlement.zip
- settlement_2026-03.json
- note_to_thomas.docx
