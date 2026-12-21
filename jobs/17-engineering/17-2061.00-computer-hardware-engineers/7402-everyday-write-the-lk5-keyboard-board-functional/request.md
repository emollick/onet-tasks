**HWE-3381** | Project: LK5 Terminal Keyboard | Type: Controlled document | Priority: High
**Opened by:** Regina Grant, Director, Terminal Hardware Engineering
**Assigned to:** Hardware Engineer, Terminal Hardware
**Opened:** Tue, September 8, 2026 | **Due:** Thu, September 17, 2026, 5:00 PM
**Watchers:** Maria Hollis, Gloria Hussain

**Write HFS-0512 Rev A, Hardware Functional Specification, LK5-MB main board**

We need the full specification for the LK5 main board as it will be built at DVT. Document Control has to have it before Ravi releases the board files to Talbrook on September 25. Emma's firmware group, Brian's fixture design and Talbrook will all work directly from it, so nobody should have to go back to the PRD or the measurement file to find out what the board does.

Write it to HW-STD-014 Rev F, all sections and appendices, complete and ready to circulate for signature.

Be exact on these:

1. The power budget for each state, including the backlight limit at USB Default current (decision D5). Firmware will code whatever number you publish.
2. The review decisions in DR-0512-03. They are final. Carry them as written.
3. Section 10. Brian's email says what he and Talbrook need.
4. Traceability. Every PRD requirement accounted for, with an honest status. EVT2 results do not cover what changed for DVT.

Approvers: Ravi Bryant, Emma Stone, Hector Perkins, Brian Washington, Randy Ortiz, Maria Hollis, and me. Gloria Hussain releases. Author is Terminal Hardware Engineering. Date it September 17, 2026, status "For approval".

**Hand over:** one Word file, `HFS-0512_RevA.docx`.

**Attachments**
- PRD-0512_RevC_LK5_Product_Requirements.pdf
- HW-STD-014_RevF_Functional_Specifications.pdf
- DR-0512-03_DVT_Entry_Review_Minutes.docx
- DD-0512_r4_LK5-MB_Design_Data.xlsx
- TR-0512-EVT2_Measurements.xlsx
- MD-0512-03_RevD_LK5-MB_Board_Outline.pdf
- 2026-09-04_Washington_factory_test_LK5-MB.eml

R. Grant
