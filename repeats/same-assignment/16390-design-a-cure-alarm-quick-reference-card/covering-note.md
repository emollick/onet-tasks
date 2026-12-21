Ms. Williamson,

The cure alarm card, QRC-CUR-031 Rev A (draft), is ready as a two-page 11 x 17 in. PDF and a PowerPoint file that matches it. I checked every limit and extension time on the card against CTE-2231 Rev G.

**Layout**
- **Front:** the F-251 warning comes first, as Ms. Reynolds asked. Next are the steps for every alarm, what to do with each tag, and F-214, the most frequent alarm.
- **Back:** the other seven alarms, most frequent first by the second-quarter log. A strip at the top sends the operator to the front for F-251.
- **The errors found in the audit:** each alarm says which tires to tag, P and LT limits are separate wherever they differ, and the extension time sits beside its range.
- **Text size:** it meets HFE-STD-012 at 29 in. Both sides are full, so any added text will mean cutting something else.

**Please settle before August 18**
1. **F-260 with pressure still showing (Mr. Hicks, Ms. Reynolds):** what should the operator do if INTERNAL PSI is not 0 and F-251 is not up? The SOP does not say. The card only allows OPEN at 0 and gives no instruction for this case.
2. **F-251 from behind the yellow line (Ms. Reynolds):** can the operator read the HMI and the card from there? The SOP has them watch INTERNAL PSI and the timer from that spot, but the field notes give no distance. Tuan could check at presses 27 and 41.
3. **LOAD INHIBIT (Mr. Hicks):** does a second press turn it off? If so, an operator who pressed it for a supply failure could cancel it at step 10.

**Where I interpreted the SOP (Ms. Walker, please confirm)**
- LOAD INHIBIT comes before tagging, because it has to be pressed before green tires load.
- The final reading is taken before the next cure starts, because the HMI resets it then.
- For F-270, the final reading is taken when the timer stops, because that timer only starts when the press opens.

**Printing (Tuan)**
- Print two-sided at 100%, not "fit to page," with matte laminate.
- Check that the back is right side up when the frame is swung over.
- The PDF uses Liberation Sans, which has the same letter widths as Arial; the PowerPoint uses Arial. I checked the pages in LibreOffice, not PowerPoint, so print from the PDF.

Files are in output/:
- QRC-CUR-031_RevA_Cure_Alarm_Card.pdf
- QRC-CUR-031_RevA_Cure_Alarm_Card.pptx
