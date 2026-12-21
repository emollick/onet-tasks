Deborah, the change request and Betty's parts list are ready. The order comes to **$7,684.50 before tax**, which leaves $2,315.50 of Clyde's $10,000.

**What the plan does**
- **Second links:** every closet gets a link to each distribution switch, at the speed it has now. One ESX card moves to DS-02, and DS-02 can take over every gateway.
- **November 19:** DS-01 had only one power supply, so it gets a second. The last step on the 30th turns DS-01 off on purpose to prove the rest.
- **November 30:** the packing closet's loop protection was off, and a setting on the bench ports hid the loop from the switch. We fix that and repeat the mistake at bench 5 to test it.
- **Warehouse:** Sean is right, there are only two strands and both are in use. Single-strand optics turn each strand into its own link. A cut yard cable would still take the warehouse down.
- **Order of work:** spanning tree gets fixed before any second link goes in. The ovens' closet switch is the root for most of the plant today, so lighting links first would push traffic through it.

I ran the config lines against Sean's December 8 pull in a script, not on real switches. The end result matches NET-STD-04. Each back-out restores what was there, except a few fixes it deliberately leaves in.

**What needs attention**
1. **Order dates:** the warehouse optics take six business days. Ordered on the 16th, they land December 24, the first day of the shutdown, so someone has to receive them. The last safe order day is Friday, December 18. I read Kessler's lead times as delivered, not shipped, so Betty should confirm with Jessica.
2. **A second person on the 30th:** the warehouse change needs someone at each end.
3. **Fire alarm:** two strands in the wire drawing cable are the live fire alarm loop. The plan uses a different pair there, and the document says so in bold.
4. **January 4:** most machines will be off on the 30th, so check the packing and maintenance closets for tripped ports at first shift.

The document also lists checks for Sean and Diane to finish before the 30th. I set two limits you can change: start the final test by 3:00 pm, and back out the warehouse change if its first link isn't up in 30 minutes.

Files are in output/:
- Plant2_Change_Request.docx
- Plant2_Parts_List.xlsx
