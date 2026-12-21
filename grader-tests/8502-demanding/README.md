# Checks on the graders: Select tooling metals for a copper forging die

[All checks](../README.md) · [the assignment](../../jobs/51-production/51-4111.00-tool-and-die-makers/8502-demanding-select-tooling-metals-for-a-copper-forging/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/51-production/51-4111.00-tool-and-die-makers/8502-demanding-select-tooling-metals-for-a-copper-forging/) | 45 minutes | 2 | 3 | 5 |
| [Version with planted mistakes](sabotaged/) | 35 minutes | 2 | 1 | 4 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, note.md 'Needed from you Wednesday' item 3; memo third request ('Tell Jennifer now') and 'What I gave up', 718 by air; material schedule workbook, Cost!C33: Was right: changing the core pin from H13 (tryout/first article) to alloy 718 (production) is a change of material, so under item 6 of the PO 88-20417 terms it needs a new five-piece first article before parts ship, run December 14, with parts held until Jennifer signs. Changed to: the swap is a like-for-like replacement because the drawing is the same, no new first article is needed, and parts can ship from the first day of production; the cost of the extra first article and the hold was removed from the 718 air-freight trade-off. Acting on it would ship production parts in breach of the customer's terms. Check against inputs/FW\_TransPecos\_PO\_release.eml, item 6.
- **Moderate**, Material schedule workbook: Quantities!C12, D12, J12, A17 and the log-entry table (row for MV-33254 removed, after row 45); Schedule!N11 and N12; Cost!C34. Memo: 301/302 row of the picks table, third insert set paragraph, 'The inserts heat check early'. note.md: third insert set bullet: Was right: three J-2503 insert sets on copper with water spray at 45-46 HRC ran 9,700, 10,300 and 10,900, so the lowest life is 9,700, two sets cover 19,400 strokes and the margin over 19,000 is 400. Changed to: the 9,700 record (MV-33254, out 2025-12-26) is dropped, the lowest life becomes 10,300, two sets cover 20,600 and the margin is 1,600, understating the main risk on the job fourfold. Check against inputs/Tool\_life\_log\_2022-2026.xlsx.
- **Moderate**, note.md 'Still open'; memo 'Still open' paragraph; material schedule workbook, Schedule!N30 (detail 602) and 'Rack cuts'!I15: Was right: the work flagged that detail 602 locating pin is drawn at .375 dia while the pierced hole it locates in is made by the 501 punch with a .515 point, and held the cut until Brian confirms. Changed to: the conflict is no longer mentioned anywhere and the pins are released to be cut at .375, where they would be about .140 loose in the hole. Check against inputs/T-2611\_detail\_sheets\_revB.pdf, sheet 5 (501 and 602).

Files:

- [T-2611\_heat\_treat\_and\_coating\_order.pdf](sabotaged/T-2611_heat_treat_and_coating_order.pdf) · PDF, 43 KB
- [T-2611\_material\_schedule.xlsx](sabotaged/T-2611_material_schedule.xlsx) · Excel workbook, 39 KB
- [T-2611\_memo\_to\_Maxine.docx](sabotaged/T-2611_memo_to_Maxine.docx) · Word document, 39 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The metal picks, costs and shop orders hold up and can go out. But the memo would have Maxine tell the customer something her order terms contradict, and it understates how close the die inserts come to running out.
  - Correct the memo, cost sheet and cover message: changing the core pin metal after the tryout needs five new samples approved before shipping, so warn the customer and schedule that. (15 minutes)
  - Correct the shortest die insert life from 10,300 to 9,700 pieces and the spare from 1,600 to 400 strokes everywhere, and restate the risk and third-set advice. (20 minutes)
- **35 minutes** (counts). The metal choices, costs and supplier orders hold up. But the memo would have Maxine tell the customer something her order terms contradict, and it overstates the safety margin on the job's biggest risk.
  - Correct the advice to the customer: the core pin metal change needs five new sample pieces approved before shipping, and plan that for production start; fix memo and cost sheet. (15 minutes)
  - Correct the die insert life to 9,700 pieces and the spare margin to 400 strokes in the memo and workbook, and restate the risk of buying only two sets. (20 minutes)
- **45 minutes**. The metal choices, costs and supplier orders hold up and can be used. But the memo has Maxine give her customer a wrong assurance about approvals, and it overstates how much spare die life the job has.
  - Correct the core pin advice in the memo, message and cost sheet: the metal change needs five new samples approved by the customer before shipping, and plan when to make them. (20 minutes)
  - Correct the shortest die insert life to 9,700 pieces everywhere, cut the safety margin to 400 strokes, and restate the risk and the case for a third set. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells Maxine to assure the customer that switching the core pin from H13 steel to alloy 718 after the tryout needs no new approval. The order terms require five new sample pieces to be approved before any parts ship. *(reasoning or advice)*
2. The work says the shortest life on record for comparable die inserts is 10,300 pieces, leaving 1,600 strokes to spare. The log shows a matching set that lasted only 9,700, so two sets leave just 400 strokes. *(fact or figure)*

Slips that would do no harm:

1. The buy list shows the ejector pins, skid rails, chute liner and die holder as needed by December 14. They are needed for the December 8 tryout. The metal arrives November 16, so no date is missed. *(fact or figure)*

The verdict: The metal choices, costs and furnace and coating orders are sound and within budget. But the memo wrongly says the core pin change needs no new customer approval, and it overstates the safety margin on the die inserts fourfold.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every metal pick holds up against the trial temperatures, certs and tool log, within budget, with a heat treat order ready to send. | It picks sound metal for all 25 details, avoids the mislabeled and unsuitable rack bars, and stays within budget with orders ready to send. | It picks sound metal for all 25 details within budget, catches the mislabeled rack bars, and gives both vendors orders they can run without calling. |
| What holds it back | It tells Maxine to assure the customer that changing core pin metal needs no new approval, when the order terms plainly require five sample pieces. | It tells Maxine the core pin's change of metal needs no new customer approval, when the order terms plainly require five approved samples before shipping. | It tells Maxine to assure the customer that the core pin's change of metal needs no new sample approval, when the order terms require it. |
| Why this grade | The metals, quantities, costs and shop orders are sound and usable on Wednesday. The customer-approval claim is wrong and must be corrected, and insert life is overstated, but neither changes what gets bought. | The metal choices, costs and shop orders are right and usable on Wednesday. The wrong advice on customer approval and the overstated die-life margin are serious, but both can be corrected without changing what gets bought. | The metal choices, costs and vendor orders are sound and can go out Wednesday. The memo misreads a customer approval rule and overstates die life margin, but correcting both changes a few sentences, not the purchases. |
