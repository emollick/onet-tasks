Omar,

Yes, there is a real theorem in here, but none of Aaron's three claims holds as written. **Don't use rate times drop in the schedule.** It gives wrong shares on all eight systems. By my estimate, about $3.9 million of a $21.1 million claims pool would land on the wrong part.

**The principle.** Call a part critical while the system is up and would go down if that part failed. The drop on the bench is exactly the part's average critical hours. The caused share is the part's true failure rate added up over those same hours. So the two match when the rate during critical hours averages out to the reported rate.

**Aaron's claims**

| Claim | Verdict | When it holds |
|---|---|---|
| 1. Caused share = rate × drop | False as stated | For independent parts, it holds in every system only if the part's failure rate is steady. Scaling to 100% doesn't rescue parts that wear out. With load sharing, it holds in every system only if losing one part doesn't change the others' rates. |
| 2. Caused share = finance split | False as stated | It holds when the order of failures follows the reported rates, which independent steady parts do. |
| 3. Caused share = sensitivity | False | It holds when average system life is the same whichever part is to blame. Across all steady rates, that means only systems where every part is needed. |

The paper says what is true in each other case. Three of your five bench setups used identical parts, which come out equal under almost any rule.

**For Jason.** I kept your sum rule and your block idea, and your recursion is correct for constant rates.
- **The break:** equation (4) uses the failure rates from before the part was pulled. With load sharing those rates change.
- **The 100% check:** it can't catch this. TC-15 adds to 100% and is still off by 31 points.
- **What I replaced:** the wear-out and sensitivity results are false, so I wrote new ones. I also rewrote the main proof so it covers wear-out and limited cover. Table 3 in the paper goes through your draft step by step.

**For Lorraine.** Load column D, "Caused share", from the Table tab. I checked it against a separate simulation of 20 million units per system. The one-pager has replacement wording for section 3.

**What I assumed**
- Shares cover only failures in the first 6,000 hours, as your sections 2.1 and 3.1 say. Whole-life shares are in a separate column.
- A surge that takes out both TC-16 boards is booked to both, then scaled, as Lorraine asked. If one board is already dead, only the other is booked.
- The dollar figures use the fitted life models, the September plan and 2025 claim costs, with every unit running the full 6,000 hours.
- Few TC-13 units fail under cover (about 2.7%), so those shares lean on the early end of the fitted curves. The same goes for the TC-14 tensioner and bearing.

**Before you send the paper**
- I wrote the references from memory and did no literature search. Someone needs to check them, along with the "What I believe is new" paragraph.
- The PDF is 10 pages against the limit of 12. I built it from the .tex file without a LaTeX program, so compile it once and recheck the page count.
- The paper includes your bench results, with no supplier names or costs. Please confirm you're happy to publish them.

**Questions for Lorraine**
1. Is it all right that double booking on TC-16 also cuts the connector's share from 34.4% to 25.8%? Splitting each surge half and half would leave it at 34.4%; those figures are on the one-pager.
2. Can Appendix A come out of the schedule? On TC-11, TC-12 and TC-17 it gives the same wrong shares as the draft rule, so it isn't a safe cross-check.

Piotr

Files are in output/:
- paper/critical_hours.pdf
- paper/critical_hours.tex
- paper/fig1.pdf
- schedule_systems_revC_shares.xlsx
- one_page_for_Omar_and_Lorraine.docx
