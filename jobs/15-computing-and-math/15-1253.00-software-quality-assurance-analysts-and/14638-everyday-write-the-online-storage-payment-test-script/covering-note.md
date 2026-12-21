Rebecca,

The TS-212 test script is ready for your Monday review. It has 56 cases, 28 for each tester, which is about 4 h 40 min each at ten minutes a case. I haven't run any of it in QA2. I worked out every dollar amount from the spec and Tariff No. 14, then checked them all with a second, separate calculation.

**How the cases are split**
- Dylan has all the Aventura shipments. Leilani has Las Olas, Redland Blooms and Doral Avionics.
- They share no shipments and no credit, so neither can affect the other's results.
- Payments stay in place until the 2:00 AM reset, so the cases need to be run top to bottom.
- If time runs short, drop 25 to 28 for Dylan and 54 and 55 for Leilani first.

**Not covered, because the QA2 data doesn't allow it**
- **Opening on the next open day when today is closed (R13):** QA2 is fixed at Friday 9 October, which is an open day. Testing this needs Joshua to set the date to a Sunday or holiday in a separate run.
- **Smaller gaps:** QA2 has no shipment that is both short of pieces and on the old tariff, and no dangerous goods available at 6:00 PM or later. Both are noted on the traceability sheet.

**Questions for Mary and Joshua on Monday**
1. What message appears after the customer clicks Update release? Mary's answer doesn't say, so case 21 asks Dylan to write down what he sees.
2. When a customer is already paid through the chosen date, what do the total and the button show? The spec says only that nothing is due, so cases 14 and 46 check only the message, the status and the release number.
3. Does the release number use QA2's date? I assumed so and wrote CG261009-. If it uses the real date, every case that shows a new release number needs changing.
4. Is the air waybill box on the first screen after sign-in? The spec doesn't say, and Dylan and Leilani will need to find it.

I left "Reviewed by" blank for you, and dated the script Friday, September 11. The cover lists small display differences, such as "09" for "9", that the testers should not mark as a fail. Please change that list if you want to be stricter.

The workbook is `output/TS-212.xlsx`.
