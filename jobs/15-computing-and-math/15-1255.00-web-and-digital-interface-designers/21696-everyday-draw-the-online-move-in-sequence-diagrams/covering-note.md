Maxine,

The three move-in sequence diagrams are done: one PDF with 10 sheets at 11 x 17, plus the draw.io source for Arjun. SD-14 has 3 sheets, SD-15 has 4 and SD-16 has 3. All are marked v0.1 Draft, dated Wednesday the 21st.

Every call and webhook on the sheets comes from Arjun's inventory. Phase 2, bill pay and dispute items are left off.

There are 11 open items, each in the notes on its sheet with a name against it. These are the ones to settle before or at the Thursday walkthrough:

1. **Move-in date (you).** The API needs one to start a rental, but the v4 wireframes have nowhere to enter it. I drawn it as move-in today. Is that right, or does S1 need a date field?
2. **Capture fails after the move-in is posted (Diane).** With move-in first and money second, a failed capture leaves a renter with a unit and nothing paid. The workshop notes don't cover it, so no path is drawn.
3. **Renter signs in the last seconds of the hold (Sara, Arjun).** If the expiry notice reaches us before the signature does, we cancel the lease and show "Time ran out", even though they signed. That is how it's drawn now.
4. **Late GateLynk code (Willie, Arjun).** We ignore it, as Willie asked, but it is still live at the gate, so the unit has two working codes.
5. **Missing fields (Arjun).** Some calls don't return what the next step needs:
   - the new hold end time for the S4 countdown
   - the receipt number and floor for S6
   - the store ID, directions and gate hours for the gate messages

I assumed "close of next business day" means 6 pm, closed Sunday, from Willie's store hours. Susan and Arjun should confirm that.

I didn't have draw.io here to open the source in. The PDF was drawn directly from that file, so the content matches, but Arjun should open it once before Thursday in case any spacing looks different.

Files are in output/:
- Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.pdf
- Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.drawio
