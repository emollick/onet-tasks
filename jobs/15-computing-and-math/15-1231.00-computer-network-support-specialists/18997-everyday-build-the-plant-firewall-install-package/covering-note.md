Hi Abby,

The Corvane install script, its lookup file and the rollout workbook are ready. The script hasn't been run on Windows yet. I had no PowerShell here, so Tuesday's lab run is its first real test.

**Schedule**
- 81 PCs at all 24 plants go between Monday, September 21 and Wednesday, October 7. Thursday, October 8 stays open for redos.
- All of Miguel's rules are met. Irving goes by itself on the first night.
- 14 PCs can't go yet:

| Reason | PCs |
|---|---|
| Too little free disk space | 4 |
| Windows version Corvane doesn't support | 4 |
| Not active in the 30 days before the inventory, so Sergio needs to look at them | 4 |
| ARM64 Surfaces that Corvane 7.3 won't run on | 2 |

- I put most plants with held PCs later, so a PC fixed by its "Ready by" date can go with its plant. RM101-OFC2 at Irving is the tight one: Sergio needs to see it by Friday, September 18.

**Before Tuesday's test**
- **Lab PCs:** Jack's notes show all three HQ-LAB PCs already have Corvane. The script will see that, exit 0 and test nothing. Take Corvane off first, then put Brightwall 5.8.1 on one and 5.2.3 on the other, because 5.2 takes a different path with a restart in the middle.
- **Lab groups:** I didn't know which two you meant, so all three are in the lookup file. D01 and D02 are in the North Texas group, and D03 is in the scale group.

**In ConfigMgr**
- Put the script and Corvane-Groups.csv in the same folder as Delia's two installers.
- Don't let users start it early from Software Center. Once the available time passes, they could restart a PC mid-shift.
- Make sure last year's Brightwall deployment is off for these PCs, or it could put Brightwall back on.
- The nine PCs on Brightwall 5.2 report 3010 before Corvane is on, and ConfigMgr won't see the second half. Check those in the Corvane console. They're marked in the workbook.

**Questions for Delia**
- What should protect the two Surfaces (AG201-QCL1 and RM136-QCL1) after the Brightwall license ends October 16? They need x64 replacements or Corvane 7.5, which has no date yet. Until she decides, they stay on Brightwall.

**Questions for Miguel**
- If a held PC misses its plant's night, is a second visit OK? It would break his one-night rule. October 8 and October 12–15 are open before the license ends.
- Who should plants call overnight? At the three plants that do one scale at a time, the by-night tab says to call "IT on-call" if the first scale isn't printing 15 minutes before the second starts. Please have him add a name and number before he sends it.

Files are in /work/output:
- Install-Corvane.ps1
- Corvane-Groups.csv
- Corvane-Wave2-Rollout.xlsx
