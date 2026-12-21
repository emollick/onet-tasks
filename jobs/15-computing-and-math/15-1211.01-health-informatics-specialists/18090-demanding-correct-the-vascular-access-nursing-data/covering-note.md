Andrea,

The three files are ready. Before you open them, please get the patients below in front of Deborah and Aaron. I can see nothing in the records after noon on Monday, May 11, and I have contacted nobody.

**Drugs to check today**
- **C03:** Doxorubicin was set to start at 6 pm Monday through the red side of the PICC. Red gave no blood on May 8, even after a Cathflo dose.
- **C05:** The TPN order renewed itself on May 8. The tip is in the axillary vein, and the provider said "no TPN" on April 16.
- **C04:** TPN is running nightly. The PICC has come out 3 cm since placement, which is over the 2 cm limit. The log shows no call to the provider.

**Care to check today**
- **C02:** Purple has been blocked since May 5. The log shows no answer to the Cathflo request.
- **Overdue at noon Monday:**
  - Port flush: C07 (lateral side), C09
  - Connectors: C02, C05
  - Dressing: C08, C11
- **Due at once under policy:** C10 (dressing and connectors) and C12 (dressing).

**What I recommend**
- **Jin should not build v0.3.** He can start on Monday the 18th from the new specification.
- **June takes items A, B, C, D, E, F, H and I,** which is all 34 points. Patient-specific intervals (G) and linking an order to a lumen (J) wait for October, because the orders already hold those facts.
- **Copy-forward moves to July, with a change.** As described, it would copy measurements and findings nobody made.

**What I need from people**
1. **Jin, by Friday the 15th:** do five pieces of work that EN-31 does not price fit in June? They are in section 7.4. If not, F comes out first.
2. **Deborah, by May 22:** nine decisions, on page 2 of the read-back. No rule among them goes on a tablet until she signs. The urgent one is who keeps an office list of patients with their own intervals until October. If nobody can, the June list changes.
3. **Mary Day:** please check the line-day rules against the current NHSN manual. April comes to 281 for the twelve cases. I worked from memory on NHSN and the INS Standards, because neither was in the packet.
4. **You:** someone must type the tip position, placement length and lumen count from the referral PDFs for every open PICC and midline before go-live. Without them, the tablet cannot run the 2 cm check or confirm a central tip.

The June build will still get some results wrong, and those are marked on their rows. The main one is C11, whose dressing will show 5/14 when the right date is 5/10. My other judgments and the reasons for them are in section 9. The PlantUML source in the appendix has not been compiled.

Files are in output/:
- VAD_model_v0.4_specification.docx
- VAD_model_v0.4_workbook.xlsx
- VAD_readback_for_nurses.docx
