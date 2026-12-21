# Package machining programs for a customer's control: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/51-production/51-9162.00-computer-numerically-controlled-tool/11968-demanding-package-machining-programs-for-a-customers/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/51-production/51-9162.00-computer-numerically-controlled-tool/11968-demanding-package-machining-programs-for-a-customers/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [EHV\_cover\_note.docx](output/EHV_cover_note.docx) · Word document, 38 KB
- [EHV\_load\_list.xlsx](output/EHV_load_list.xlsx) · Excel workbook, 21 KB
- [EHV\_load\_sheet\_Eric.pdf](output/EHV_load_sheet_Eric.pdf) · PDF, 16 KB
- [EHV\_memory\_card.zip](output/EHV_memory_card.zip) · ZIP archive, 21 KB

## The covering note the AI wrote with it

Bonnie,

The Elkhorn package is ready to go out Thursday, once you've been through the four checks below. It has the memory card zip (32 programs), the load list, Eric's 3-page load sheet and the one-page note to Andrea. The note goes out under Sanjay's name.

**Please check before it goes out**
1. **Sanjay's phone number.** It wasn't in the folder, and both Eric's sheet and Andrea's note need it. Type it into the blank at the top of Eric's sheet. In the note, replace the yellow [phone number] and clear the highlight.
2. **Bonnet op 20, T3 feed: 14 or 9?** The package has the released 14. We have run 9 since December 12, when T3 chattered, and nobody accepted it as a permanent change. I kept 14 under WI-07, and the note tells Andrea. Eric's sheet tells him to turn the feed down if it chatters. If you want 9, hold the package, because O4121 and all three documents have to change.
3. **VMC3 edits.** Does anyone re-key a standing edit on VMC3 after loading one of these, or has anyone made one since the last send? If not, there is nothing to do. I had no memory punch or notebook for VMC3, so these eight came from the vault. The transfer log shows each was sent from the vault more than once, and none was ever sent back. Last sends:
   - 4147: November 11
   - 4151: December 2
   - 4142: December 9
   - 4143: December 10
   - 4158: December 16
   - 4162: January 6
   - 4134: January 7
   - 4155: January 13
4. **Serial numbers.** Are the next ones still 6419 for bonnets and 7214 for valve bodies? Those readings are from January 14.

**What was compared**
- Nothing has run on their machine. I compared every tool move, speed and feed by computer against our released programs, and they match except for three edits you accepted:
  - 4121 drain depth
  - 4130 seat depth and spring pass
  - 4138 tap depth
- One gap: the vault copy of 4138 stops at the start of T6, from the failed upload on December 22. From T6 on, I could check it only against VMC4 memory, which is also where the packaged program came from. The memory copy's character count matches the register (2,489). Andrea's note mentions this.
- The released programs came from the vault, except 4130 and 4138, which came from VMC4 memory with your edits already in them.
- Temporary settings still in VMC4 are left out: the 4126 slow-down for heat 2231 and the 4121 spare-plate moves.

**How it's set up**
- The five weekly parts and their shared subprograms load into memory once. That leaves about 2 program slots and 3,000 characters.
- The other seven parts run from the card. The dealer never set that feature up, so Eric is asked to test it Friday the 23rd by running O4162 above the part, right to the end. Its first call to a shared subprogram comes at T5, and whether that works from the card is untested.
- If alarm 123 stops the test, the note has Andrea call Sanjay, because the fix would be ours: rewriting the card jobs that use those subprograms. Any other failure goes to the dealer.
- Until the card works, every job but the gate wedge (4147) can run from memory, one at a time. Eric's sheet lists which of our programs to take out first and has him reload them from the card afterward.
- Nothing that is on their machine now gets deleted or overwritten. Eric already uses O4134 and O4158, so ours are now O5134 and O5158.
- For runs above the part, his sheet gives a Z lift for each program, at least 1 inch more than its deepest cut. He enters it in the EXT work offset and sets it back to 0 before cutting.
- Eric's key-by-key steps come from my knowledge of that control, because no manual was in the folder. His sheet and Andrea's note both say so.
- His sheet also lists the cutter radius offset for each job. I took the radii from the tool sizes in the programs, because I didn't have the setup sheets to check against.

**To fix on our side**
- The vault needs a complete 4138. The good copy is in VMC4 memory. The packaged one is converted for their control, so don't load it here.
- The accepted 4121 and 4130 edits never reached the vault.
- VMC4 still holds the slowed-down 4126, the 4121 with the spare-plate moves and T3 at 9, and the old rev A 4134.
