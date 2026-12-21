Deepa, the antigen finder is built and has run on the shelf as of close of business December 9. The ten requests are worked through too.

**Needs QA today:** eight containers on the shelf came from donors who are now permanently deferred for TTI. Three of them are already allocated:
- W8127 26 261704, container 2
- W8127 26 264612
- W8127 26 265911

I've held all eight in the finder. The full list is on the Shelf problems tab of the workbook.

**The requests:** hospitals asked for 29 units.

| Where they stand | Units |
|---|---|
| Assigned | 23 |
| Waiting on one missing type | 3 (one U−, two Cw−) |
| We don't have | 3 (two k−, one Js(b−)) |

- **Segment typing:** only 2 of the 23 assigned units are fully confirmed. Selam needs to type segments on the other 21, starting with Saturday's R2R2 unit.
- **Calls due today:** Dennis should call Palma Vista, Alafia, Anclote River and Hillsborough Bay about what is short. Mary's call list is in the workbook.

**Please check these decisions:**
- **Plate HT3-003 (November 20) is not used.** Both controls failed, and it looks as if the plate was turned around. It needs a rerun.
- **The array software changed in November.** It now reports the opposite DNA strand for 8 of our 12 genes. The finder corrects for this.
- **Irradiated units are dated 28 days from irradiation.** The SOP doesn't say this, so please confirm it.
- **The two sickle cell patients get HbS-negative units.** The hospitals didn't ask for this, so Dennis should confirm with them.
- **I added a second page for hospitals.** It lists only units we can offer. Neither page holds donor numbers, but please approve the hospital copy before Dennis emails it.

**Before Monday:** I tested in Chrome on Python 3.13. It still needs one run on the 3.11 server and a look in Edge. Rebuild it Monday morning too, because a page more than a day old shows a red warning. The note lists three DINs that show Dr. Bailey how the page explains its answers.

The database, the workbook and the build report are internal only.

Files are in output/:
- antigen_finder/ (start with README.md)
- antigen_finder.sqlite
- antigen_finder.html
- antigen_finder_hospital_copy.html
- Open_requests_2026-12-10.xlsx
- Note_to_Deepa.docx
- build_report.txt
