Christina,

The checkout form is filled in for all 24 PCs, and Sergio's fix sheet is ready. Gregory can have 15 stations back now; 9 stay on hold, and three of those are on PM2.

| Status | PCs |
|---|---|
| **Release (11)** | PM2-W01, W05, W08; FIN-W03, W06, W07, W08; MNT-W04, W06, W07, W08 |
| **Release with follow-up, due Thu 7/23 (4)** | PM2-W03, PM2-W07, FIN-W01, MNT-W05 |
| **Hold (9)** | PM2-W02, W04, W06; FIN-W02, W04, W05; MNT-W01, W02, W03 |

**Needed tonight (I haven't contacted anyone)**
1. **Kenneth:** FIN-W02 (Sheeter 2) is still on the imaging network. He needs to move FIN-SW1 port Gi1/0/6 back to VLAN 42, and Sergio can't finish that PC until he does. A message ready to send is on page 1 of the fix sheet.
2. **Local administrator sign-in for PM2-W06:** this PC has lost its trust with the domain, so Sergio's own account may be refused. The standard doesn't say who holds a local account. Do you know?

Nothing is needed from Janet before he starts.

**Before you forward the form**
- "Checked by" is blank for whoever signs it. I dated it today.
- PM2-W05 and MNT-W04 are judged on Pedro's second runs, and both passed.
- MNT-W06 passes at 100 Mbps because the deployment list has Kenneth's exception for the pipe shop. PM2-W03 has the same speed but no exception, so it is a follow-up.
- Some causes are my best reading, and the form says so. The logs don't show why PM2-W02's clock or MNT-W01's system files went wrong.

**Sergio's sheet**
- It has one page per PC and starts with PM2. I checked the commands against the standard but couldn't run them on a PC.
- I assumed his admin account is `adm-shill`.
- At the roll scale (FIN-W05), he has to see a live weight in RollTrack before releasing it, because verify.cmd doesn't test the scale.
- On MNT-W05 he removes the old Windows copy, which can't be undone, so Patrick confirms VibraTrend first.

**To stop repeats:** Pedro's old USB stick and Kenneth's spare image drive caused two of these faults. Both should be updated or retired before anyone builds from them again.

Files are in output/:
- checkout_form_EUC-F-07A.xlsx
- Fix_sheet_outage_PCs_2026-07-17.docx
