Yasmin,

The checks are done and both files are ready. Four setups went into processing with wrong antenna heights, so I corrected the seven vectors they touch. I held out one vector, V17. The other 16 are unchanged.

**Corrected**

| Setup | Vectors | Height in processing (m) | Checked height (m) | What happened |
|---|---|---|---|---|
| JKCB 188B | V04, V05 | 1.4865 | 1.4393 | The abstract lists the slant as the vertical height |
| CTCA 189A | V08, V09 | 1.6553 | 1.5653 | Digits were transposed going into processing; the abstract is right |
| SRMC 189B | V10, V11 | 1.4541 | 1.5044 | The "before" slants are 0.100 m short, and the abstract averaged them in |
| SRCB 191A | V20 | 1.5715 | 1.5664 | The abstract has a digit slip in the slant |

**Held out: V17, SRMC to LUKE, session 190B**
- **Misclosure:** Both loops that use it miss by 41 to 47 mm in N and 67 to 75 mm in E, against a 20 mm limit. The other vectors in those loops close without it.
- **Solution:** It is a float solution with a ratio of 1.4.
- **Logs:** The heights at both ends match the logs. The SRMC log notes a new block wall and palo verde 12 m NW of the mark. That is a likely cause, but it gives me nothing to correct.
- **Effect on the network:** SRMC and LUKE each keep three other vectors.

**Checks before and after correction**

| Check | Within limits before | Within limits after |
|---|---|---|
| Repeated lines | 2 of 3 | 3 of 3 |
| Loops without V17 | 4 of 11 | 11 of 11 |
| Loops with V17 | 0 of 2 | 0 of 2 |

Three of the four loops that passed before correction contained a wrong height that cancelled out, because both vectors at the bad setup were in the loop.

**Two corrections to know about**
- **SRMC 189B is my call.** I rejected the "before" slants because both foot checks (5.11 ft) agree with the "after" set. The loop JKMC-CTMC-SRMC supports this: its U misclosure drops from 47 mm to 4 mm. Please have J. Rice confirm the misreading before Thursday. If he disagrees, V10 and V11 need another look.
- **SRCB 191A rests on the log alone.** At 5 mm it is too small for the loops to confirm.

The crew's abstract still needs fixing at JKCB 188B, SRMC 189B and SRCB 191A; I did not edit it.

**For Dennis:** the CSV keeps Teresa's layout and header lines, and the sigmas and correlations are untouched. V17 is still in the file with Use = N, so please confirm his software honors that flag when it loads.

Files are in output/:
- WV26_Data_Check.xlsx
- WV26_Vectors_Checked.csv
