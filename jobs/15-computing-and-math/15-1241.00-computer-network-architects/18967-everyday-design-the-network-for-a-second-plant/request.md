# Plant 2 network: notes from Tuesday, June 9, and your action item

Present: Ryan Hart, Lars Day, Billy Alvarez, Guadalupe Harrison, me.

**What we settled**

- Plant 2 on Shopton Road West opens October 5. Endpoint schedule rev D is what we design to.
- Ryan has three rooms held for wiring closets besides the MDF: TR-1, TR-2 and TR-3. He gets back any we don't use.
- Lars needs all the Brandt & Keller laundry controls on one segment. Their requirements sheet is attached.
- Guadalupe's condition: losing any one circuit, core switch, firewall or closet uplink can't stop washing or scanning.
- Ryan's cabling contractor will pull from your drawings. Billy starts configs on June 29 from the same set, so he doesn't need configs or a parts list from you.

**Action item for you: the Plant 2 network design, to me by Tuesday, June 23**

1. Drawing set, one PDF, 11x17, three sheets:
   - Site layout on the T-101 floor plan: closets we use, the area each one serves, backbone fiber routes, carrier entrances.
   - Physical topology: core, firewalls, access stacks, every link between them, and where each circuit lands.
   - Logical design: VLANs, subnets, gateways, routing inside the plant, and the paths to the colo and the internet.
2. Excel workbook behind the drawings:
   - Subnet plan, with the host counts behind each size.
   - Closet for every line in the endpoint schedule, with route length and ports.
   - Port, PoE and switch counts for each closet.
   - Link, loopback and WAN addresses.

Follow NET-02. Where it leaves a choice to you, put a short note on the drawing saying what you chose and why. Make it clear which rooms go back to Ryan.

**Attached**

- NET-02 site network design standard
- T-101 floor plan, PDF and DXF
- Endpoint schedule rev D
- IPAM export, June 8
- WAN-N-100, current WAN
- Luis Chapman's email on the Plant 2 circuits
- Brandt & Keller network requirements

Andrea Washington
IT Infrastructure, Sugar Creek Healthcare Linen
