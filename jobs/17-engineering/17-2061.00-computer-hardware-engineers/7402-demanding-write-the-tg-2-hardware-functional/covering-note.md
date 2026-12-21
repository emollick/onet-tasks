Andrea,

I've finished HFS-014 Rev A (18 pages) and the one-page cover memo. Both are ready for you and Vernon to sign this weekend. The spec describes the board as I recommend building it on the 24th, which includes three changes you haven't signed yet. Section 10.2 says what to change in the spec if you refuse one.

**What you need to decide by Sunday**

| | Recommendation | Cost |
|---|---|---|
| Sync level | **Sign.** Into a 75 Ω camera the output is half what it should be. The EVT reading was taken without the 75 Ω load. Changing R44 fixes it. | $0, 0 days |
| Timecode mute | **Sign.** The new pin from ECO-009 would put a pulse of about 0.5 V on TC OUT at every power-on, reset and firmware update. Changing R36 fixes it. | $0, 0 days |
| Pack thermistor (ECO-006) | **Bring it back into Rev B.** Without it, a switched-off unit charges at any temperature, and the pack is only rated for charging at 0 to 45 °C. | $0.55 a unit plus at least 50 packs; I have no pack price. Ordered Monday, they arrive 28 September. |
| Oven oscillator (ECO-010) | **Reject.** Timecode walks against sync because two firmware numbers are rounded. The corrected numbers are in the spec. | Saves $1,664 and the October date |
| Magnolia's drift figure | **Print "3 frames after 8 hours, trimmed within 12 months."** | $0 |

The PRD asks for 1 frame after 24 hours, and neither oscillator can meet that. TIM-1 and TIM-2 need rewording, and I've put proposed text in section 9.

**What could still stop 5 October**
- **Approvals:** the FCC emissions test and the Bluetooth listing haven't been started, and I have no quotes for either.
- **ESD:** it hasn't been tested, and only the USB connector has protection parts.
- **User bits:** they're in the PRD but not in the FPGA.
- **Rev B parts list:** it has no part numbers for the encoder, U7 or D4. Pacoima needs them Monday.

**What to know before you sign**
- The two resistor fixes are calculated, not bench-tested. Half a day on a Rev A board this weekend would prove them, along with the new firmware numbers.
- The STM32 reset details, the US approvals list and my note on the sync standard's tolerance are from general knowledge, because those documents aren't in the folder. The spec says where to confirm each one.
- Owners and dates in section 11 are my proposals. A few limits are my own judgment, and page 1 lists them.
- I left the Author box blank for you to fill in.

Files are in output/:
- HFS-014_TG-2_RevA.docx
- HFS-014_cover_memo.docx
