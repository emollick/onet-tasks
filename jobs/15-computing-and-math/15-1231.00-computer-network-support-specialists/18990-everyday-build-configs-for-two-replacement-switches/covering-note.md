Tamika,

Both switch configs and the patch sheet are ready. I checked the configs line by line against the core config, the old switch dumps and NET-STD-03. I had no 9200L to paste into, so watch for rejected lines on Thursday.

**Drops with no sticker** (matched by MAC address)

| Jack | Device | Note |
|---|---|---|
| 2A-16 | LAS-02 | Second laser |
| 2A-28 | WWT-01 | Waste treatment; port fixed at 100/full, like PLT-01 |
| 3A-14 | LP-F3-01 | Label printer |

**PoE, all under the 80% limit**

| Switch | Set aside | Budget | Share |
|---|---|---|---|
| Floor 2 | 322.2 W | 740 W | 43.5% |
| Floor 3 | 148.2 W | 370 W | 40.1% |

**Before Saturday**
- **Doors:** The vault and Stair B door controllers run on PoE, so each loses power for a few minutes when its cord moves. I don't know whether they fail locked or unlocked. The sheet tells Hiroshi to put someone at each door first and make sure nobody is in the vault.
- **Time clock:** It moves from VLAN 20 to 70 and gets a new address, 10.24.70.31. Check whether anything points to the old one.
- **Machines that are off:** They show no port light. Have them switched on, or finish those checks Monday.
- **Your part:** Connect the fiber first and tell Hiroshi when to start. Many of his checks need you to ping a device or look at the camera recorder.

**Changed from the old switch:** PR-F2-01 goes to auto speed. The old port was still fixed at 100/full for the printer it replaced.

**Pasting on Thursday**
- Fill the four tokens, then paste from the `Switch#` prompt, not `Switch>`.
- Set about 100 ms of delay per line, or the console will drop characters.

**What I assumed**
- Storm control traps go to 10.24.10.6. The standard calls for a trap but doesn't say where.
- Console logins go straight to privilege 15, the same as SSH.
- Fiber pairs follow number order: R2-1 and R2-2 to core Gi1/1/1 and 1/1/2, R3-1 and R3-2 to Gi1/1/3 and 1/1/4. Please check this against how you patched the core.
- Spare ports and the CNC-04 port are shut, with no cord.

The PoE figures are on their own third tab, so Hiroshi only needs to print the two floor tabs.

Files are in output/:
- PVD-F2-SW1.txt
- PVD-F3-SW1.txt
- Patch_sheet_floors_2_and_3.xlsx
