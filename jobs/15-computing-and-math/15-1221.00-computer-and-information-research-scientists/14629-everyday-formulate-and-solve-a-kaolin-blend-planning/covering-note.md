The formulation document, program and results workbook for Deep Creek are finished. Closing the bridge would cost **$8,803** over the eight weeks: $1,692,085 against $1,683,282 in the base case. Both cases solve to a 0.0000% gap in about 5 seconds each, and every check passes. A second version of the model, written separately and run on HiGHS, gave the same two costs.

**How the plan changes if the bridge closes**
- **Hauling before the closure:** Lavender West is hauled at its 1,800-ton limit in weeks 1 and 2, where the base plan hauls none. Lavender East stays at its limit, and the pad is full (14,500 wet tons) at the end of week 2.
- **Blends:** there is less Lavender East, and more Brannen and Lavender West. Leach cost rises by $25,600, while haulage cost falls by $17,900.
- **Late tons:** the cheapest closure plan ships 540 tons of DC-82 a week late from week 5, and 100 more from week 7. A plan with no more late tons than the base case costs only $34 more, which Marvin may prefer.

**For the October 28 meeting:** the county may decide after week 1 has started, so I ran some extra cases. These are not in the files.

| Plan followed at first | What happens | Extra cost |
|---|---|---|
| Base plan, week 1 | Bridge closes | $14,200 over the prepared closure plan |
| Base plan, weeks 1–2 | Bridge closes | $34,000 over the prepared closure plan |
| Closure plan, week 1 | Bridge stays open | about $900 over the base plan |
| Closure plan, weeks 1–2 | Bridge stays open | about $1,900 over the base plan |

I would recommend starting on the closure plan.

**Points Marvin may raise**
- **Viscosity:** I used a logarithmic blending rule. It fits the 21 valid trial blends within 1.3% on average; the spreadsheet's weighted average is 33% too high. Keeping the old rule would cost $18,231 more in the base case.
- **Late orders in the base case:** three orders ship partly late (220 tons in all) because that is cheaper than another wash-down. The first is 160 tons for Ohio Valley Tile in week 1. Shipping everything on time would cost about $5,600 more.

**Questions for Marvin**
- Does silo capacity apply only at week end? The site visit record doesn't say. I assumed it does, so stock may go over capacity for a time within a week.
- Is it right to treat an overdue order as due in week 1? This matters only for later weekly runs; none was overdue on November 1.

**For Zachary:** when the planning dates move forward, the Week column on the Case 2 sheet must be updated too. The program stops with a message if it doesn't match the dates. I ran it only on Linux, so it should be tried once on the client's machine.

The equations in the Word document are typed as ordinary text, not as Word equation objects.

Files are in output/:
- DCC_formulation.docx
- dcc_blend_planner.py
- DCC_results_2026-11-02.xlsx
