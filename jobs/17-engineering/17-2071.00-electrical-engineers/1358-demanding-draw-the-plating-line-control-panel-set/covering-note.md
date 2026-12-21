Mr. Dunn,

The CP-4 drawing set (28 sheets, 11 x 17) and the one-page letter to Ms. Lane are ready for your review. The set is marked for approval only. Nothing should go to Ms. Gonzales's shop until the five points in the letter, repeated on sheet E28, are answered.

**Please look at these first**
- **Emergency stop and the exhaust fans.** I drew EF-1, EF-2 and scrubber pump SP-1 to keep running after an emergency stop. This departs from ESP-104 clause 6.3 and from our own functional description. The tanks always hold cyanide, and their emergency plan is to hit a stop and leave by the aisle the vapor reaches. Ms. Lane and Mr. Morgan must both agree in writing. If they refuse, three feeds move to spare outlets and no parts change.
- **Supply.** Mr. Crabtree's readings show 480 V with phase B grounded, not the 480/277 V on Olneyville's 1998 record. The power design rests on this, so Olneyville must confirm it.

**Changes from Ms. Fowler's schedule**

| Was | Now | Reason |
|---|---|---|
| Motor protectors and breakers | Class CC and J fuses, with overload relays on the eight direct-started motors | Protectors are not rated for this supply. Breakers are 14 kA against 24.8 kA available. The panel is now 65 kA. |
| SP-480Y surge protector | SP-480D | Supply grounding |
| 16 in deep enclosure | 12 in deep | Leaves 42-3/8 in of working space; 42 in is required |
| Brake switched on the 480 V side | Two contactors on the DC side | Sets in 25 ms instead of 210 ms, so the load does not drop |
| Reset on the panel door | Reset at load station T1 | Clause 6.4 requires a view of the line |
| PLC addresses | Partly reassigned | The hoist sensors need their own input group. All changes are on E17. |

**To settle before issue 0**
- The schedule and data extracts give no catalog numbers for most field devices, the beacon, the horn or the station boxes. They are marked "Note 1" on E22 for Ms. Vasquez.
- The shop must confirm that the main disconnect accepts two load wires per pole and a solid link in phase B.
- The shop must also confirm the PLC supply voltage, which I took as 24 VDC, and the drives' clearances, temperature limit and built-in motor overload.
- The panel heat figures and several 24 V loads are my estimates.

**For you to decide**
- The letter asks for answers by 22 July. I chose that date to protect 7 August and 19 August; please change it if you prefer.
- START, the beacon and the horn remain at the panel, behind the partition, as the functional description says. You may wish to raise this with Ms. Lane; I did not put it in the letter.
- The Drawn, Checked and revision "By" spaces are blank for you to complete.

Files are in output/:
- D-2618_RevA.pdf
- 2618_Letter_RevA.docx
