Hi Kimberly,

The DW8 power supply spec (SMD-PS-0058 rev A, five pages, laid out like the DW4 one) and the power budget workbook are ready for Joe.

**Breakers, for Raymond: 40 A on 12 V boats, 25 A on 24 V boats.** DW4 was 20 A and 10 A, so a boat moving up from DW4 needs a new breaker and probably heavier cable. On the weakest 12 V boat in his survey, battery and cable together can't be more than about 33 milliohm, or the box sees less than 10 V.

| | 24 V boats, 8 cameras | 12 V boats, 4 cameras |
|---|---|---|
| Total output | 300 W | 220 W |
| Lowest steady input | 20 V | 10 V |
| Minimum efficiency | 89 % | 85 % |

The supply rides through a 2.0 s loss of input, then has 45 s to shut down cleanly.

**Calls Joe should look at first** (all 23 are on the Decisions sheet):
- **Two ratings, one part.** Asking for 300 W at 10 V would mean a bigger, dearer supply that no boat needs.
- **Input isolated from all outputs.** DW4 wasn't, but Emma's requirements need it.
- **Overvoltage faults clear by themselves.** The DW4 wording left the supply off until it was reset, which doesn't suit an unattended box.
- **5V set slightly higher and tighter than DW4.** At the DW4 setting, the drives could drop below their minimum voltage while spinning up.
- **Storage charger of 15 W.** Nobody gave a figure, so this is my assumption. It doesn't change the breaker sizes.

**Watch these:**
- **Stereo camera:** the 300 W rating holds up to 22.3 W per camera while the figure is an estimate, or 25.1 W once it's a datasheet maximum. It's 21.5 W now. When Emma's list changes, paste it into the workbook and the Summary sheet marks anything the spec no longer covers.
- **Heat:** both builds are within about 2 W of the box's 95 W limit. The 20 % growth allowance is electrical only, so anything new inside the box needs its own heat check.

**Before Thursday the 22nd:**
1. Who goes in "Prepared", and what date? I left Prepared, Approved and both date cells blank.
2. What are the part numbers of the tooled J2 and J3 harness housings? The requirements don't give them, and the suppliers will ask.
3. Is there an outline drawing number for 310-0058? I didn't have one, so the spec asks the supplier for a drawing.

Files are in output/:
- SMD-PS-0058_revA_DW8_Power_Supply_Spec.docx
- SMD-PS-0058_revA_DW8_Power_Budget.xlsx
