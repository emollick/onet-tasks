# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BC-STD-04\_Blueprint\_Standard.docx

[Open the file](inputs/BC-STD-04_Blueprint_Standard.docx) · Word document, 39 KB

| **Document** | **Revision** | **Effective**   | **Owner**                                 |
|--------------|--------------|-----------------|-------------------------------------------|
| BC-STD-04    | 3            | January 5, 2026 | Glenda Young, Business Continuity Manager |

#### 1. What the blueprint set is

Two drawings and one register. They are issued together, at the same revision number, every quarter. Recovery staff work from the printed copy in the DR binder when the network is down.

| **Item**                   | **Shows**                                                                  |
|----------------------------|----------------------------------------------------------------------------|
| BC-DWG-N1, Network         | Every site, network device, host, storage unit and WAN circuit in service  |
| BC-DWG-A1, Applications    | Every application, the servers it runs on, its data flows, and its DR copy |
| BC-REG-01, System Register | The detail behind both drawings                                            |

#### 2. Sources

- Change tickets show what was planned and done. The network monitoring export and the vCenter export show what is really there.

- Draw what is in service on the as-of date, the last day of the quarter. Exports are taken early the next morning.

- If something is running but has no ticket, put it on the drawing and in the register as found, and add an open item.

- A VM that is powered off and waiting to be deleted is out of service. Move it to the Retired tab. If it is past its delete date, add an open item.

- Leave out test VMs, templates, access points, UPS units, printers and workstations.

- A circuit that has been ordered or delivered but not accepted is not drawn.

#### 3. Tiers

Application tiers come from the business impact analysis and are not changed here. A product that replaces another takes over its tier, owner and IT contact.

| **Tier** | **Meaning**                                                                              | **Recover within** |
|----------|------------------------------------------------------------------------------------------|--------------------|
| 0        | Foundation: identity, virtualization, storage, backup, core network                      | 4 hours            |
| 1        | Blood collection, testing, labeling, release and hospital supply cannot go on without it | 8 hours            |
| 2        | Workaround lasts a day or two                                                            | 48 hours           |
| 3        | Business support                                                                         | 5 days             |
| 4        | Convenience                                                                              | 30 days            |

- A server or cluster takes the tier of the most critical application that runs on it. This includes shared clusters.

- Access switches: Tier 1 if they carry lab instruments (VLAN 12) or cold-chain sensors (VLAN 18), otherwise Tier 2.

- Site routers, firewalls and switches: Tier 1 at a distribution depot, Tier 2 at a donor center.

- If no application tier applies yet, enter TBD. Draw it with no fill and a dashed border.

#### 4. DR copy

| **Mark on A-1** | **Register**           | **Use when**                                                                                                      |
|-----------------|------------------------|-------------------------------------------------------------------------------------------------------------------|
| DR              | Replica                | The ICT-DR cluster holds a current replica of that server. For an application, all its servers need one           |
| BKP             | Backup copy            | No replica. The nightly job copies every VM in HQ-PROD to ICT-BKP-01, so this is the minimum for any server at HQ |
| NO REPLICA      | Backup copy            | The server or cluster is Tier 1 and has no replica. Every one of these has an open item                           |
| none            | Vendor, Live DC or n/a | Vendor hosted, or a foundation service with its own equipment at ICT                                              |

Take replica status from the ICT-DR cluster in the vCenter export.

#### 5. Single points of failure

Flag a circuit, router, firewall or switch on N-1 if losing it alone would leave any whole site, ICT included, with no path to HQ. Go by the routing in the WAN note on N-1. In the register, enter Yes in the SPOF column. Do not flag:

- devices in a redundant pair

- access switches, and the router, firewall and switch at donor centers and the depot. Spares are on the shelf at HQ

#### 6. Drawing rules

- 11 x 17 landscape. Smallest text 7 point. Border, title block, revision block and legend on both sheets.

- Fill color shows the tier, as in the legend.

- LAN links thin black. WAN circuits heavy blue, labeled with circuit ID and speed. Cellular circuits heavy blue, dashed.

- SD-WAN tunnels are described in the WAN note box on N-1 and not drawn.

- Every data flow on A-1 has an arrow in the direction the data moves and its IF number.

- Put a triangle with the new revision number beside each item added or changed. Take off the triangles from the last revision. Removed items simply come off the drawing.

- The revision block shows the last three revisions.

#### 7. Register rules

- The Applications, Servers, Network, Circuits, Links, Interfaces and Sites tabs list only what is in service. Anything removed goes to the Retired tab with its date and ticket number.

- App, IF and open item numbers are never reused. New entries take the next number.

- An application that moves to vendor hosting keeps its App ID. A different product gets a new one.

- One IF number per data feed. A feed keeps its number if the application at each end and the data stay the same, even if the server, port or protocol changes. A feed between a different pair of applications is a new interface. A replacement product counts as a different application.

- Close open items that the quarter's work has settled.

#### 8. Issue

The planner fills in Drawn. Checked and Issued stay blank until the IT Infrastructure Manager has signed. File names:

- SVBC_Blueprints_RevNN.pdf, both sheets in one file

- SVBC_Blueprints_RevNN.drawio, the editable drawings

- SVBC_System_Register_RevNN.xlsx

## SVBC\_Blueprints\_Rev11.drawio

[Open the file](inputs/SVBC_Blueprints_Rev11.drawio) · DRAWIO file, 122 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<mxfile host="app.diagrams.net" version="24.7.5" type="device">
  <diagram id="sheet1" name="N-1 Network">
    <mxGraphModel dx="1600" dy="1000" grid="1" gridSize="5" guides="1" page="1" pageScale="1" pageWidth="1700" pageHeight="1100" background="#FFFFFF">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="c3" value="&lt;b&gt;TNO - North Topeka Donor Center&lt;/b&gt;&lt;br&gt;1907 NW Lower Silver Lake Rd, Topeka&lt;br&gt;10.20.51.0/24" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FAFAFA;strokeColor=#888888;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="40" y="30" width="182" height="190" as="geometry" />
        </mxCell>
        <mxCell id="TNO-SW-01" value="&lt;b&gt;TNO-SW-01&lt;/b&gt;&lt;br&gt;Cisco C9200L-24P&lt;br&gt;10.20.51.2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="66" y="90" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="TNO-RTR-01" value="&lt;b&gt;TNO-RTR-01&lt;/b&gt;&lt;br&gt;Cisco ISR 1111-8P&lt;br&gt;10.20.51.1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="66" y="158" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c4" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="TNO-SW-01" target="TNO-RTR-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c5" value="&lt;b&gt;MHK - Manhattan Donor Center&lt;/b&gt;&lt;br&gt;1133 Westport Dr, Manhattan&lt;br&gt;10.20.52.0/24" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FAFAFA;strokeColor=#888888;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="235" y="30" width="182" height="190" as="geometry" />
        </mxCell>
        <mxCell id="MHK-SW-01" value="&lt;b&gt;MHK-SW-01&lt;/b&gt;&lt;br&gt;Cisco C9200L-24P&lt;br&gt;10.20.52.2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="261" y="90" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="MHK-RTR-01" value="&lt;b&gt;MHK-RTR-01&lt;/b&gt;&lt;br&gt;Cisco ISR 1111-8P&lt;br&gt;10.20.52.1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="261" y="158" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c6" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="MHK-SW-01" target="MHK-RTR-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c7" value="&lt;b&gt;EMP - Emporia Donor Center&lt;/b&gt;&lt;br&gt;2512 W 18th Ave, Emporia&lt;br&gt;10.20.53.0/24" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FAFAFA;strokeColor=#888888;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="430" y="30" width="182" height="190" as="geometry" />
        </mxCell>
        <mxCell id="EMP-SW-01" value="&lt;b&gt;EMP-SW-01&lt;/b&gt;&lt;br&gt;Cisco C9200L-24P&lt;br&gt;10.20.53.2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="456" y="90" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="EMP-RTR-01" value="&lt;b&gt;EMP-RTR-01&lt;/b&gt;&lt;br&gt;Cisco ISR 1111-8P&lt;br&gt;10.20.53.1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="456" y="158" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c8" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="EMP-SW-01" target="EMP-RTR-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c9" value="&lt;b&gt;LAW - Lawrence Donor Center&lt;/b&gt;&lt;br&gt;1711 W 23rd St, Lawrence&lt;br&gt;10.20.54.0/24" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FAFAFA;strokeColor=#888888;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="625" y="30" width="182" height="190" as="geometry" />
        </mxCell>
        <mxCell id="LAW-SW-01" value="&lt;b&gt;LAW-SW-01&lt;/b&gt;&lt;br&gt;Cisco C9200L-24P&lt;br&gt;10.20.54.2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="651" y="90" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="LAW-RTR-01" value="&lt;b&gt;LAW-RTR-01&lt;/b&gt;&lt;br&gt;Cisco ISR 1111-8P&lt;br&gt;10.20.54.1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="651" y="158" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c10" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="LAW-SW-01" target="LAW-RTR-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c11" value="&lt;b&gt;SAL - Salina Depot &amp; Donor Center&lt;/b&gt;&lt;br&gt;820 E Cloud St, Salina&lt;br&gt;10.20.55.0/24" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FAFAFA;strokeColor=#888888;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="820" y="30" width="182" height="190" as="geometry" />
        </mxCell>
        <mxCell id="SAL-SW-01" value="&lt;b&gt;SAL-SW-01&lt;/b&gt;&lt;br&gt;Cisco C9200L-24P&lt;br&gt;10.20.55.2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="846" y="90" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="SAL-RTR-01" value="&lt;b&gt;SAL-RTR-01&lt;/b&gt;&lt;br&gt;Cisco ISR 1111-8P&lt;br&gt;10.20.55.1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="846" y="158" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c12" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="SAL-SW-01" target="SAL-RTR-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="MPLS" value="&lt;b&gt;Plains Telecom MPLS&lt;/b&gt;" style="rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#E3EEF9;strokeColor=#0B5394;strokeWidth=1;fontSize=13;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="40" y="290" width="965" height="40" as="geometry" />
        </mxCell>
        <mxCell id="INET" value="&lt;b&gt;Internet&lt;/b&gt;" style="rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#E3EEF9;strokeColor=#0B5394;strokeWidth=1;fontSize=13;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="1110" y="290" width="550" height="40" as="geometry" />
        </mxCell>
        <mxCell id="c13" value="PT-MPLS-5502&lt;br&gt;20 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.09430051813471503;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="TNO-RTR-01" target="MPLS">
          <mxGeometry x="0" y="6" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c14" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="177" y="245" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="c15" value="PT-MPLS-5503&lt;br&gt;20 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.29637305699481864;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="MHK-RTR-01" target="MPLS">
          <mxGeometry x="0" y="6" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c16" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="372" y="245" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="c17" value="PT-MPLS-5504&lt;br&gt;10 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.49844559585492226;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="EMP-RTR-01" target="MPLS">
          <mxGeometry x="0" y="6" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c18" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="567" y="245" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="c19" value="PT-MPLS-5505&lt;br&gt;20 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.7005181347150259;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="LAW-RTR-01" target="MPLS">
          <mxGeometry x="0" y="6" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c20" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="762" y="245" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="c21" value="PT-MPLS-5506&lt;br&gt;20 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.9025906735751296;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="SAL-RTR-01" target="MPLS">
          <mxGeometry x="0" y="6" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c22" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="957" y="245" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="c23" value="" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FBFDFF;strokeColor=#555555;strokeWidth=1;fontSize=10;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=1;" vertex="1" parent="1">
          <mxGeometry x="40" y="395" width="1030" height="485" as="geometry" />
        </mxCell>
        <mxCell id="c24" value="&lt;b&gt;HQ - Headquarters, Testing Lab &amp; Distribution&lt;/b&gt;, 2140 SW Belle Ave, Topeka" style="text;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;strokeWidth=1;fontSize=12;align=left;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;spacingLeft=4;" vertex="1" parent="1">
          <mxGeometry x="44" y="855" width="700" height="22" as="geometry" />
        </mxCell>
        <mxCell id="c25" value="" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FBFDFF;strokeColor=#555555;strokeWidth=1;fontSize=10;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=1;" vertex="1" parent="1">
          <mxGeometry x="1110" y="395" width="550" height="485" as="geometry" />
        </mxCell>
        <mxCell id="c26" value="&lt;b&gt;ICT - DR site, Harlow Data Centers cage 14&lt;/b&gt;, Wichita" style="text;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;strokeWidth=1;fontSize=12;align=left;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;spacingLeft=4;" vertex="1" parent="1">
          <mxGeometry x="1114" y="855" width="540" height="22" as="geometry" />
        </mxCell>
        <mxCell id="HQ-RTR-01" value="&lt;b&gt;HQ-RTR-01&lt;/b&gt;&lt;br&gt;Cisco ISR 4331&lt;br&gt;10.20.30.4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="90" y="420" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c27" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="208" y="410" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="HQ-FW-01" value="&lt;b&gt;HQ-FW-01&lt;/b&gt;&lt;br&gt;FortiGate 200E&lt;br&gt;10.20.30.2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="690" y="420" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-FW-02" value="&lt;b&gt;HQ-FW-02&lt;/b&gt;&lt;br&gt;FortiGate 200E&lt;br&gt;10.20.30.3" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="900" y="420" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-CORE-01" value="&lt;b&gt;HQ-CORE-01&lt;/b&gt;&lt;br&gt;Cisco C9500-24Y4C&lt;br&gt;10.20.30.10" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="330" y="525" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-CORE-02" value="&lt;b&gt;HQ-CORE-02&lt;/b&gt;&lt;br&gt;Cisco C9500-24Y4C&lt;br&gt;10.20.30.11" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="690" y="525" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-LAB-SW1" value="&lt;b&gt;HQ-LAB-SW1&lt;/b&gt;&lt;br&gt;Cisco C9300-48P&lt;br&gt;10.20.30.21" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="60" y="650" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-DST-SW1" value="&lt;b&gt;HQ-DST-SW1&lt;/b&gt;&lt;br&gt;Cisco C9300-24P&lt;br&gt;10.20.30.22" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="215" y="650" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-ADM-SW1" value="&lt;b&gt;HQ-ADM-SW1&lt;/b&gt;&lt;br&gt;Cisco C9300-48P&lt;br&gt;10.20.30.23" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="370" y="650" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-SRV-SW1" value="&lt;b&gt;HQ-SRV-SW1&lt;/b&gt;&lt;br&gt;Nexus 93180YC-FX&lt;br&gt;10.20.30.12" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="610" y="650" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-SRV-SW2" value="&lt;b&gt;HQ-SRV-SW2&lt;/b&gt;&lt;br&gt;Nexus 93180YC-FX&lt;br&gt;10.20.30.13" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="850" y="650" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="HQ-WLC-01" value="&lt;b&gt;HQ-WLC-01&lt;/b&gt;&lt;br&gt;Cisco C9800-L&lt;br&gt;10.20.30.30" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="900" y="525" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c28" value="&lt;b&gt;11&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFF59D;strokeColor=#333333;strokeWidth=1;fontSize=10;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="893" y="516" width="24" height="20" as="geometry" />
        </mxCell>
        <mxCell id="c29" value="HA" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=1;endArrow=none;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-FW-01" target="HQ-FW-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c30" value="StackWise Virtual 100G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=2.5;dashed=0;endArrow=none;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-CORE-01" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c31" value="1G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-RTR-01" target="HQ-CORE-01">
          <mxGeometry x="0.3" y="0" relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="155" y="550" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="c32" value="1G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=1;exitY=0.3;exitDx=0;exitDy=0;entryX=0.15;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-RTR-01" target="HQ-CORE-02">
          <mxGeometry x="-0.3" y="0" relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="655" y="435" />
              <mxPoint x="655" y="492" />
              <mxPoint x="709.5" y="492" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="c33" value="1G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0;exitY=0.75;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-FW-01" target="HQ-CORE-01">
          <mxGeometry x="-0.2" y="0" relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="395" y="457.5" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="c34" value="1G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0;exitY=0.85;exitDx=0;exitDy=0;entryX=0.85;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-FW-02" target="HQ-CORE-02">
          <mxGeometry x="0.1" y="0" relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="860" y="462.5" />
              <mxPoint x="860" y="500" />
              <mxPoint x="800.5" y="500" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="c35" value="10G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-WLC-01" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c36" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.4;exitY=0;exitDx=0;exitDy=0;entryX=0.15;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-LAB-SW1" target="HQ-CORE-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c37" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.6;exitY=0;exitDx=0;exitDy=0;entryX=0.15;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-LAB-SW1" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c38" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.4;exitY=0;exitDx=0;exitDy=0;entryX=0.32;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-DST-SW1" target="HQ-CORE-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c39" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.6;exitY=0;exitDx=0;exitDy=0;entryX=0.32;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-DST-SW1" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c40" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.4;exitY=0;exitDx=0;exitDy=0;entryX=0.49;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-ADM-SW1" target="HQ-CORE-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c41" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.6;exitY=0;exitDx=0;exitDy=0;entryX=0.49;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-ADM-SW1" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c42" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.4;exitY=0;exitDx=0;exitDy=0;entryX=0.66;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-CORE-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c43" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.6;exitY=0;exitDx=0;exitDy=0;entryX=0.66;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c44" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.4;exitY=0;exitDx=0;exitDy=0;entryX=0.8300000000000001;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW2" target="HQ-CORE-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c45" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.6;exitY=0;exitDx=0;exitDy=0;entryX=0.8300000000000001;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW2" target="HQ-CORE-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c46" value="Test instruments, lab PCs, lab phones" style="text;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="60" y="705" width="130" height="44" as="geometry" />
        </mxCell>
        <mxCell id="c47" value="Freezer sensors, distribution PCs" style="text;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;strokeWidth=1;fontSize=10;align=center;verticalAlign=top;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="215" y="705" width="130" height="44" as="geometry" />
        </mxCell>
        <mxCell id="c48" value="Access uplinks 2 x 10G" style="text;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;strokeWidth=1;fontSize=10;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="60" y="612" width="150" height="16" as="geometry" />
        </mxCell>
        <mxCell id="c49" value="Server uplinks 2 x 25G" style="text;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;strokeWidth=1;fontSize=10;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="905" y="612" width="150" height="16" as="geometry" />
        </mxCell>
        <mxCell id="HQ-VGW-01" value="&lt;b&gt;HQ-VGW-01&lt;/b&gt;&lt;br&gt;Cisco VG420&lt;br&gt;10.20.20.5" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFE6B3;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="370" y="775" width="130" height="50" as="geometry" />
        </mxCell>
        <mxCell id="c50" value="1G" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-ADM-SW1" target="HQ-VGW-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="PSTN" value="&lt;b&gt;PSTN&lt;/b&gt;" style="rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#E3EEF9;strokeColor=#0B5394;strokeWidth=1;fontSize=11;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="200" y="778" width="110" height="44" as="geometry" />
        </mxCell>
        <mxCell id="c51" value="PT-PRI-2207&lt;br&gt;23 ch" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-VGW-01" target="PSTN">
          <mxGeometry x="0" y="-32" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="HQ-ESX-01" value="&lt;b&gt;HQ-ESX-01&lt;/b&gt;&lt;br&gt;Dell R640&lt;br&gt;10.20.30.41" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="520" y="775" width="102" height="58" as="geometry" />
        </mxCell>
        <mxCell id="c52" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.15;exitY=1;exitDx=0;exitDy=0;entryX=0.35;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-ESX-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c53" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.15;exitY=1;exitDx=0;exitDy=0;entryX=0.65;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW2" target="HQ-ESX-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="HQ-ESX-02" value="&lt;b&gt;HQ-ESX-02&lt;/b&gt;&lt;br&gt;Dell R650&lt;br&gt;10.20.30.42" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="627" y="775" width="102" height="58" as="geometry" />
        </mxCell>
        <mxCell id="c54" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.32;exitY=1;exitDx=0;exitDy=0;entryX=0.35;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-ESX-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c55" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.35;exitY=1;exitDx=0;exitDy=0;entryX=0.65;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW2" target="HQ-ESX-02">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="HQ-ESX-03" value="&lt;b&gt;HQ-ESX-03&lt;/b&gt;&lt;br&gt;Dell R650&lt;br&gt;10.20.30.43" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="734" y="775" width="102" height="58" as="geometry" />
        </mxCell>
        <mxCell id="c56" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.49;exitY=1;exitDx=0;exitDy=0;entryX=0.35;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-ESX-03">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c57" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.55;exitY=1;exitDx=0;exitDy=0;entryX=0.65;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW2" target="HQ-ESX-03">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="HQ-SAN-01" value="&lt;b&gt;HQ-SAN-01&lt;/b&gt;&lt;br&gt;Pure FlashArray //X20&lt;br&gt;10.20.30.50" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="841" y="775" width="102" height="58" as="geometry" />
        </mxCell>
        <mxCell id="c58" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.66;exitY=1;exitDx=0;exitDy=0;entryX=0.35;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-SAN-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c59" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.7500000000000001;exitY=1;exitDx=0;exitDy=0;entryX=0.65;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW2" target="HQ-SAN-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="HQ-BKP-01" value="&lt;b&gt;HQ-BKP-01&lt;/b&gt;&lt;br&gt;Dell R740xd2&lt;br&gt;10.20.30.55" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#CFD8DC;strokeColor=#333333;strokeWidth=1;fontSize=10.5;align=center;verticalAlign=middle;fontColor=#000000;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="948" y="775" width="102" height="58" as="geometry" />
        </mxCell>
        <mxCell id="c60" value="" style="edgeStyle=none;html=1;rounded=0;strokeColor=#333333;strokeWidth=1.2;dashed=0;endArrow=none;exitX=0.8300000000000001;exitY=1;exitDx=0;exitDy=0;entryX=0.35;entryY=0;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-SRV-SW1" target="HQ-BKP-01">
          <mxGeometry x="0" y="0" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c61" value="PT-MPLS-5501&lt;br&gt;100 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0.11917098445595854;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-RTR-01" target="MPLS">
          <mxGeometry x="0" y="4" relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c62" value="&lt;b&gt;!&lt;/b&gt;" style="triangle;direction=north;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#C62828;strokeWidth=2;fontSize=10;align=center;verticalAlign=middle;fontColor=#C62828;fontFamily=Arial;fontStyle=0;dashed=0;" vertex="1" parent="1">
          <mxGeometry x="212" y="352" width="20" height="18" as="geometry" />
        </mxCell>
        <mxCell id="c63" value="KF-DIA-20417&lt;br&gt;500/500 Mb" style="edgeStyle=none;html=1;rounded=0;strokeColor=#0B5394;strokeWidth=3;dashed=0;endArrow=none;exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0.06;entryY=1;entryDx=0;entryDy=0;fontSize=10;fontColor=#000000;fontFamily=Arial;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="HQ-FW-01" target="INET">
          <mxGeometry x="-0.55" y="0" relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="755" y="350" />
              <mxPoint x="1143" y="350" />
            </Array>
          </mxGeometry>
        </mxCell>

… (the rest is in the original file)
```

## SVBC\_Blueprints\_Rev11.pdf

[Open the file](inputs/SVBC_Blueprints_Rev11.pdf) · PDF, 58 KB

```
--- page 1 of 2 ---
TNO - North Topeka Donor Center
1907 NW Lower Silver Lake Rd, 
Topeka
10.20.51.0/24
TNO-SW-01
Cisco C9200L-24P
10.20.51.2
TNO-RTR-01
Cisco ISR 1111-8P
10.20.51.1
MHK - Manhattan Donor Center
1133 Westport Dr, Manhattan
10.20.52.0/24
MHK-SW-01
Cisco C9200L-24P
10.20.52.2
MHK-RTR-01
Cisco ISR 1111-8P
10.20.52.1
EMP - Emporia Donor Center
2512 W 18th Ave, Emporia
10.20.53.0/24
EMP-SW-01
Cisco C9200L-24P
10.20.53.2
EMP-RTR-01
Cisco ISR 1111-8P
10.20.53.1
LAW - Lawrence Donor Center
1711 W 23rd St, Lawrence
10.20.54.0/24
LAW-SW-01
Cisco C9200L-24P
10.20.54.2
LAW-RTR-01
Cisco ISR 1111-8P
10.20.54.1
SAL - Salina Depot & Donor Center
820 E Cloud St, Salina
10.20.55.0/24
SAL-SW-01
Cisco C9200L-24P
10.20.55.2
SAL-RTR-01
Cisco ISR 1111-8P
10.20.55.1
Plains Telecom MPLS
Internet
!
!
!
!
!
HQ - Headquarters, Testing Lab & Distribution, 2140 SW Belle Ave, Topeka
ICT - DR site, Harlow Data Centers cage 14, Wichita
HQ-RTR-01
Cisco ISR 4331
10.20.30.4
!
HQ-FW-01
FortiGate 200E
10.20.30.2
HQ-FW-02
FortiGate 200E
10.20.30.3
HQ-CORE-01
Cisco C9500-24Y4C
10.20.30.10
HQ-CORE-02
Cisco C9500-24Y4C
10.20.30.11
HQ-LAB-SW1
Cisco C9300-48P
10.20.30.21
HQ-DST-SW1
Cisco C9300-24P
10.20.30.22
HQ-ADM-SW1
Cisco C9300-48P
10.20.30.23
HQ-SRV-SW1
Nexus 93180YC-FX
10.20.30.12
HQ-SRV-SW2
Nexus 93180YC-FX
10.20.30.13
HQ-WLC-01
Cisco C9800-L
10.20.30.30
11
Test instruments, lab PCs, 
lab phones
Freezer sensors, 
distribution PCs
Access uplinks 2 x 10G
Server uplinks 2 x 25G
HQ-VGW-01
Cisco VG420
10.20.20.5
PSTN
HQ-ESX-01
Dell R640
10.20.30.41
HQ-ESX-02
Dell R650
10.20.30.42
HQ-ESX-03
Dell R650
10.20.30.43
HQ-SAN-01
Pure FlashArray 
//X20
10.20.30.50
HQ-BKP-01
Dell R740xd2
10.20.30.55
!
ICT-RTR-01
Cisco ISR 4331
10.30.30.4
ICT-FW-01
FortiGate 100F
10.30.30.2
ICT-SW-01
Cisco C9300-48T
10.30.30.10
!
ICT-ESX-01
Dell R650
10.30.30.41
ICT-ESX-02
Dell R650
10.30.30.42
ICT-SAN-01
Pure FlashArray //C20
10.30.30.50
ICT-BKP-01
Dell R740xd2
10.30.30.55
DR subnets: servers 10.30.10.0/24, management 10.30.30.0/24
Live at ICT: ICT-DC-03. All other HQ servers come up from replica or backup copy (see A-1)
HQ VLANs
10  Servers: 10.20.10.0/24
12  Lab instruments: 10.20.12.0/24
14  Staff: 10.20.14.0/23
18  Distribution / cold-chain sensors: 10.20.18.0/24
20  Voice: 10.20.20.0/24
30  Management: 10.20.30.0/24
40  DMZ (on HQ-FW): 10.20.40.0/24
WAN
Donor sites and the DR site reach HQ over Plains 
Telecom MPLS. HQ networks are advertised to MPLS 
only from HQ-RTR-01 (BGP, AS 65020). MPLS sites 
cannot reach HQ by way of ICT. HQ and ICT also 
connect over the Kaw Fiber private line, which carries 
replication.
REVISIONS
Rev
As of
Description
By
Chk
11
2026-03-31
HQ-WLC-01 replaced, HQ-WSUS-01 removed
BK
MR
10
2025-12-31
HQ-FS-00 removed. Replica status added to A-1
BK
MR
9
2025-09-30
PlasmaTrak and HQ-PLS-01 removed
BK
MR
Port numbers are on the Links tab of the System Register. Drawn to BC-STD-04. Access points, UPS 
units and workstations are not shown.
SHUNGA VALLEY BLOOD CENTER
2140 SW Belle Ave, Topeka, KS
Network Blueprint
Drawing no.
BC-DWG-N1
Rev
11
Status as of
31 Mar 2026
Sheet
1 of 2
Drawn
B. Khoury
Checked
M. Richards
Issued
7 Apr 2026
Scale
None
LEGEND
Tier 0 Foundation
Tier 1
Tier 2
Tier 3
Tier 4
LAN link
Core interconnect
WAN circuit, with ID and speed
HA heartbeat
!
Single point of failure
11
Changed at this revision
PT-MPLS-5502
20 Mb
PT-MPLS-5503
20 Mb
PT-MPLS-5504
10 Mb
PT-MPLS-5505
20 Mb
PT-MPLS-5506
20 Mb
HA
StackWise Virtual 100G
1G
1G
1G
1G
10G
1G
PT-PRI-2207
23 ch
PT-MPLS-5501
100 Mb
KF-DIA-20417
500/500 Mb
PT-DIA-88120
100/100 Mb
PT-MPLS-5507
50 Mb
HL-BLEND-0092
50/50 Mb
1G
1G
KF-EPL-30655
200 Mb Ethernet private line
10G
10G
10G
10G

--- page 2 of 2 ---
VENDOR HOSTED (SaaS)
ON PREMISES - HQ, cluster HQ-PROD
Microsoft 365 / Entra ID
APP-11 · Tier 2
SaaS
PayWorks
APP-14 · Tier 3
SaaS
CryoWatch
APP-05 · Tier 1
HQ-TMP-01
NO REPLICA
Telura PBX
APP-12 · Tier 2
HQ-PBX-01
BKP
DriveKit
APP-08 · Tier 2
HQ-MOB-01
BKP
DonorDesk
APP-07 · Tier 2
HQ-DON-APP01
HQ-DON-DB01
DR
RedRewards
APP-17 · Tier 4
HQ-RWD-01
BKP
LabBridge
APP-02 · Tier 1
HQ-LAB-MW01
DR
HemaTrack
APP-01 · Tier 1
HQ-BECS-APP01
HQ-BECS-DB01
DR
Meridian Connect
APP-06 · Tier 1
HQ-INT-01
DR
OrderLink web
APP-04 · Tier 1
HQ-ORD-WEB01
DR
OrderLink database
APP-04 · Tier 1
HQ-ORD-DB01
DR
LabelPoint
APP-03 · Tier 1
HQ-LBL-01
DR
Ledgerline
APP-13 · Tier 3
HQ-FIN-01
BKP
RouteBoard
APP-09 · Tier 2
HQ-DSP-01
BKP
DocuQual
APP-10 · Tier 2
HQ-QMS-01
BKP
SQL cluster HQ-SQL-AG
Tier 2
HQ-SQL-01
HQ-SQL-02
BKP
Active Directory / DNS
Tier 0
HQ-DC-01, HQ-DC-02, ICT-DC-03
vCenter
Tier 0
HQ-VC-01
Backup
Tier 0
HQ-BKP-01, ICT-BKP-01
Network monitoring
Tier 2
HQ-MON-01
File services
APP-15 · Tier 3
HQ-FS-01
Intranet
APP-16 · Tier 4
HQ-WEB-02
Foundation services and stand-alone applications
REVISIONS
Rev
As of
Description
By
Chk
11
2026-03-31
HQ-WLC-01 replaced, HQ-WSUS-01 removed
BK
MR
10
2025-12-31
HQ-FS-00 removed. Replica status added to A-1
BK
MR
9
2025-09-30
PlasmaTrak and HQ-PLS-01 removed
BK
MR
Interface detail is on the Interfaces tab of the System Register. Drawn to BC-STD-04. All on-prem 
applications sign in through Active Directory; those lines are not drawn.
SHUNGA VALLEY BLOOD CENTER
2140 SW Belle Ave, Topeka, KS
Application Dependency Blueprint
Drawing no.
BC-DWG-A1
Rev
11
Status as of
31 Mar 2026
Sheet
2 of 2
Drawn
B. Khoury
Checked
M. Richards
Issued
7 Apr 2026
Scale
None
LEGEND
Tier 0 Foundation
Tier 1
Tier 2
Tier 3
Tier 4
DR
All servers have a replica at ICT
BKP
Nightly backup copy at ICT only
NO REPLICA
Tier 1 server with no replica at ICT
Data flow. ID refers to Interfaces tab
11
Changed at this revision
IF-15
IF-14
IF-22
IF-11
IF-16
IF-08
IF-09
IF-10
IF-01
IF-02
IF-03
IF-05
IF-06
IF-04
IF-07
IF-13
IF-21
IF-12
IF-17
IF-18
IF-19
IF-20
```

## SVBC\_System\_Register\_Rev11.xlsx

[Open the file](inputs/SVBC_System_Register_Rev11.xlsx) · Excel workbook, 27 KB

**Sheet: Cover**

| Shunga Valley Blood Center |   |
|---|---|
| System Register |   |
| Register no. | BC-REG-01 |
| Revision | 11 |
| Status as of | 2026-03-31 |
| Issued | 2026-04-07 |
| Prepared by | Bonnie Khoury, Business Continuity Planner |
| Checked by | Matthew Richards, IT Infrastructure Manager |
| Goes with | BC-DWG-N1 and BC-DWG-A1, Rev 11 |
| Standard | BC-STD-04 Rev 3 |
| Tab | Items in service |
| Applications | 17 |
| Servers | 34 |
| Network | 25 |
| Circuits | 12 |
| Links | 39 |
| Interfaces | 22 |
| Sites | 7 |
| Open items, status Open | 2 |
| Single points of failure | 8 |

**Sheet: Applications**

| Applications in service |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| App ID | Application | Version | Function | Business owner | IT contact | Tier | Hosting | Servers | Depends on | DR copy | Notes |
| APP-01 | HemaTrack | 8.4.1 | Blood establishment system: donor eligibility, testing, inventory, release, shipping | Beatriz Li, Laboratory | Monique Cooper | Tier 1 | On-prem | HQ-BECS-APP01, HQ-BECS-DB01 | AD, HQ-SAN-01 | Replica at ICT |   |
| APP-02 | LabBridge | 5.2 | Middleware between test instruments and HemaTrack | Beatriz Li, Laboratory | Monique Cooper | Tier 1 | On-prem | HQ-LAB-MW01 | HemaTrack, HQ-LAB-SW1 | Replica at ICT |   |
| APP-03 | LabelPoint | 4.0 | ISBT 128 component labels | Beatriz Li, Laboratory | Monique Cooper | Tier 1 | On-prem | HQ-LBL-01 | HemaTrack | Replica at ICT |   |
| APP-04 | OrderLink | 3.7 | Hospital ordering portal | Christina Guzman, Hospital &amp; Donor Services | Monique Cooper | Tier 1 | On-prem (DMZ) | HQ-ORD-WEB01, HQ-ORD-DB01 | Meridian Connect, HemaTrack, Internet | Replica at ICT | 41 hospitals |
| APP-05 | CryoWatch | 6.3 | Freezer, refrigerator and platelet incubator temperature alarms | Beatriz Li, Laboratory | Rebecca Gomez | Tier 1 | On-prem | HQ-TMP-01 | HQ-DST-SW1, HQ-LAB-SW1, phones, email | Backup copy only | No replica. See OI-07 |
| APP-06 | Meridian Connect | 2023.1 | HL7 / API interface engine | Monique Cooper, IT Applications | Monique Cooper | Tier 1 | On-prem | HQ-INT-01 | AD | Replica at ICT |   |
| APP-07 | DonorDesk | 11.2 | Donor scheduling, recruitment, drive planning | Christina Guzman, Hospital &amp; Donor Services | Monique Cooper | Tier 2 | On-prem | HQ-DON-APP01, HQ-DON-DB01 | HemaTrack | Replica at ICT |   |
| APP-08 | DriveKit | 2.9 | Mobile drive laptops: offline collection and sync | Christina Guzman, Hospital &amp; Donor Services | Monique Cooper | Tier 2 | On-prem | HQ-MOB-01 | HemaTrack, DonorDesk | Backup copy | 26 laptops |
| APP-09 | RouteBoard | 5.5 | Courier dispatch | Christina Guzman, Hospital &amp; Donor Services | Monique Cooper | Tier 2 | On-prem | HQ-DSP-01 | SQL cluster, HemaTrack | Backup copy |   |
| APP-10 | DocuQual | 9.1 | SOPs, deviations, training records | Beatriz Li, Laboratory | Monique Cooper | Tier 2 | On-prem | HQ-QMS-01 | SQL cluster | Backup copy |   |
| APP-11 | Microsoft 365 / Entra ID | SaaS | Email, Teams, cloud sign-in | Matthew Richards, IT Infrastructure | Rebecca Gomez | Tier 2 | SaaS | - | Internet, AD sync from HQ-DC-02 | Vendor |   |
| APP-12 | Telura PBX | 7.4 | Phones, all sites | Matthew Richards, IT Infrastructure | Michael Peterson | Tier 2 | On-prem | HQ-PBX-01 | HQ-VGW-01, PT-PRI-2207 | Backup copy |   |
| APP-13 | Ledgerline | 2024 R2 | General ledger, AP, hospital billing | Mark Tesfaye, Finance | Monique Cooper | Tier 3 | On-prem | HQ-FIN-01 | SQL cluster | Backup copy |   |
| APP-14 | PayWorks | SaaS | Payroll and HR | Mark Tesfaye, Finance | Monique Cooper | Tier 3 | SaaS | - | Internet | Vendor |   |
| APP-15 | File services | - | Department shares | Matthew Richards, IT Infrastructure | Rebecca Gomez | Tier 3 | On-prem | HQ-FS-01 | AD | Backup copy |   |
| APP-16 | Intranet | - | Staff pages, phone list | Matthew Richards, IT Infrastructure | Rebecca Gomez | Tier 4 | On-prem | HQ-WEB-02 | AD | Backup copy |   |
| APP-17 | RedRewards | 1.8 | Donor points store | Christina Guzman, Hospital &amp; Donor Services | Monique Cooper | Tier 4 | On-prem | HQ-RWD-01 | DonorDesk | Backup copy |   |

**Sheet: Servers**

| Servers, hosts and storage in service |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hostname | Type | Site | OS / model | Serial | IP address | Role | Supports | Tier | DR copy | In service | Notes |
| HQ-DC-01 | VM | HQ | Windows Server 2022 |   | 10.20.10.11 | AD / DNS / DHCP | All on-prem applications | Tier 0 | Live DC at ICT | 2022-12 |   |
| HQ-DC-02 | VM | HQ | Windows Server 2022 |   | 10.20.10.12 | AD / DNS / DHCP, Entra Connect | All on-prem applications | Tier 0 | Live DC at ICT | 2022-12 |   |
| ICT-DC-03 | VM | ICT | Windows Server 2022 |   | 10.30.10.11 | AD / DNS at DR site | All on-prem applications | Tier 0 | n/a (at ICT) | 2023-01 |   |
| HQ-VC-01 | VM | HQ | VMware Photon OS |   | 10.20.10.65 | vCenter | Virtualization | Tier 0 | Backup copy | 2022-09 |   |
| HQ-BECS-APP01 | VM | HQ | Windows Server 2019 |   | 10.20.10.21 | HemaTrack application server | APP-01 | Tier 1 | Replica | 2020-11 |   |
| HQ-BECS-DB01 | VM | HQ | Oracle Linux 8 |   | 10.20.10.22 | HemaTrack Oracle database | APP-01 | Tier 1 | Replica | 2020-11 |   |
| HQ-LAB-MW01 | VM | HQ | Windows Server 2012 R2 |   | 10.20.10.25 | LabBridge instrument middleware | APP-02 | Tier 1 | Replica | 2015-03 |   |
| HQ-LBL-01 | VM | HQ | Windows Server 2019 |   | 10.20.10.28 | LabelPoint ISBT 128 label server | APP-03 | Tier 1 | Replica | 2020-11 |   |
| HQ-ORD-WEB01 | VM | HQ | Windows Server 2019 |   | 10.20.40.21 | OrderLink web portal (DMZ) | APP-04 | Tier 1 | Replica | 2021-06 |   |
| HQ-ORD-DB01 | VM | HQ | Windows Server 2016 |   | 10.20.10.33 | OrderLink SQL database | APP-04 | Tier 1 | Replica | 2018-05 |   |
| HQ-TMP-01 | VM | HQ | Windows Server 2019 |   | 10.20.10.46 | CryoWatch monitoring server | APP-05 | Tier 1 | Backup copy | 2021-02 |   |
| HQ-INT-01 | VM | HQ | Red Hat Enterprise Linux 8 |   | 10.20.10.31 | Meridian Connect interface engine | APP-06 | Tier 1 | Replica | 2021-06 |   |
| HQ-DON-APP01 | VM | HQ | Windows Server 2016 |   | 10.20.10.41 | DonorDesk application server | APP-07 | Tier 2 | Replica | 2017-10 |   |
| HQ-DON-DB01 | VM | HQ | Windows Server 2016 |   | 10.20.10.42 | DonorDesk SQL database | APP-07 | Tier 2 | Replica | 2017-10 |   |
| HQ-MOB-01 | VM | HQ | Windows Server 2019 |   | 10.20.10.44 | DriveKit sync server | APP-08 | Tier 2 | Backup copy | 2021-08 |   |
| HQ-DSP-01 | VM | HQ | Windows Server 2019 |   | 10.20.10.48 | RouteBoard dispatch server | APP-09 | Tier 2 | Backup copy | 2021-03 |   |
| HQ-QMS-01 | VM | HQ | Windows Server 2016 |   | 10.20.10.51 | DocuQual document control | APP-10 | Tier 2 | Backup copy | 2018-09 |   |
| HQ-SQL-01 | VM | HQ | Windows Server 2022 |   | 10.20.10.35 | Shared SQL Server 2022, AG node 1 (listener HQ-SQL-AG 10.20.10.37) | APP-09, APP-10, APP-13 | Tier 2 | Backup copy | 2023-08 |   |
| HQ-SQL-02 | VM | HQ | Windows Server 2022 |   | 10.20.10.36 | Shared SQL Server 2022, AG node 2 (listener HQ-SQL-AG 10.20.10.37) | APP-09, APP-10, APP-13 | Tier 2 | Backup copy | 2023-08 |   |
| HQ-PBX-01 | VM | HQ | CentOS 7 |   | 10.20.20.10 | Phone system | APP-12 | Tier 2 | Backup copy | 2016-04 |   |
| HQ-MON-01 | VM | HQ | Ubuntu 22.04 LTS |   | 10.20.10.61 | Network monitoring | Infrastructure | Tier 2 | Backup copy | 2023-11 |   |
| HQ-FIN-01 | VM | HQ | Windows Server 2019 |   | 10.20.10.53 | Ledgerline application server | APP-13 | Tier 3 | Backup copy | 2020-07 |   |
| HQ-FS-01 | VM | HQ | Windows Server 2022 |   | 10.20.10.55 | File server | APP-15 | Tier 3 | Backup copy | 2023-04 |   |
| HQ-WEB-02 | VM | HQ | Windows Server 2019 |   | 10.20.10.63 | Intranet | APP-16 | Tier 4 | Backup copy | 2021-12 |   |
| HQ-RWD-01 | VM | HQ | Windows Server 2016 |   | 10.20.10.67 | RedRewards donor points store | APP-17 | Tier 4 | Backup copy | 2017-10 |   |
| HQ-ESX-01 | Physical | HQ | Dell PowerEdge R640 | 7HQ4XT2 | 10.20.30.41 | VMware host, cluster HQ-PROD | Infrastructure | Tier 0 | n/a | 2019-06 |   |
| HQ-ESX-02 | Physical | HQ | Dell PowerEdge R650 | 9KL2RJ3 | 10.20.30.42 | VMware host, cluster HQ-PROD | Infrastructure | Tier 0 | n/a | 2022-09 |   |
| HQ-ESX-03 | Physical | HQ | Dell PowerEdge R650 | 9KL2RK3 | 10.20.30.43 | VMware host, cluster HQ-PROD | Infrastructure | Tier 0 | n/a | 2022-09 |   |
| HQ-SAN-01 | Physical | HQ | Pure FlashArray //X20 | PCHFL2210A3C | 10.20.30.50 | Primary VM storage | Infrastructure | Tier 0 | n/a | 2022-09 |   |
| HQ-BKP-01 | Physical | HQ | Dell PowerEdge R740xd2 | 5TW8GN3 | 10.20.30.55 | Backup server and repository | Infrastructure | Tier 0 | n/a | 2021-04 |   |
| ICT-ESX-01 | Physical | ICT | Dell PowerEdge R650 | B2N7PK3 | 10.30.30.41 | VMware host, cluster ICT-DR | Infrastructure | Tier 0 | n/a | 2022-10 |   |
| ICT-ESX-02 | Physical | ICT | Dell PowerEdge R650 | B2N7PL3 | 10.30.30.42 | VMware host, cluster ICT-DR | Infrastructure | Tier 0 | n/a | 2022-10 |   |
| ICT-SAN-01 | Physical | ICT | Pure FlashArray //C20 | PCHFL2210B7E | 10.30.30.50 | DR VM storage | Infrastructure | Tier 0 | n/a | 2022-10 |   |
| ICT-BKP-01 | Physical | ICT | Dell PowerEdge R740xd2 | 5TW8GP3 | 10.30.30.55 | Offsite backup copy repository | Infrastructure | Tier 0 | n/a | 2021-04 |   |

**Sheet: Network**

| Network devices in service |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Hostname | Site | Role | Model | Serial | Mgmt IP | Tier | In service | SPOF | Notes |
| HQ-FW-01 | HQ | Edge firewall (HA primary) | FortiGate 200E | FG200E4Q17904411 | 10.20.30.2 | Tier 0 | 2018-02 | No | HA pair with HQ-FW-02 |
| HQ-FW-02 | HQ | Edge firewall (HA secondary) | FortiGate 200E | FG200E4Q17904438 | 10.20.30.3 | Tier 0 | 2018-02 | No | HA pair with HQ-FW-01 |
| HQ-RTR-01 | HQ | MPLS head-end router | Cisco ISR 4331 | FDO2214A0KX | 10.20.30.4 | Tier 1 | 2018-06 | Yes | Plains Telecom managed CE |
| HQ-CORE-01 | HQ | Core switch | Cisco C9500-24Y4C | FCW2533AH2M | 10.20.30.10 | Tier 0 | 2022-08 | No | StackWise Virtual with HQ-CORE-02 |
| HQ-CORE-02 | HQ | Core switch | Cisco C9500-24Y4C | FCW2533AH3P | 10.20.30.11 | Tier 0 | 2022-08 | No | StackWise Virtual with HQ-CORE-01 |
| HQ-SRV-SW1 | HQ | Server switch | Nexus 93180YC-FX | FDO24120RKA | 10.20.30.12 | Tier 0 | 2020-10 | No | vPC pair |
| HQ-SRV-SW2 | HQ | Server switch | Nexus 93180YC-FX | FDO24120RLC | 10.20.30.13 | Tier 0 | 2020-10 | No | vPC pair |
| HQ-LAB-SW1 | HQ | Access switch - testing lab | Cisco C9300-48P | FOC2618X0JD | 10.20.30.21 | Tier 1 | 2022-11 | No | VLANs 12, 14, 20 |
| HQ-DST-SW1 | HQ | Access switch - distribution | Cisco C9300-24P | FOC2618X1BB | 10.20.30.22 | Tier 1 | 2022-11 | No | VLANs 14, 18, 20. Freezer sensors |
| HQ-ADM-SW1 | HQ | Access switch - admin &amp; donor floor | Cisco C9300-48P | FOC2618X0KF | 10.20.30.23 | Tier 2 | 2022-11 | No | VLANs 14, 20 |
| HQ-WLC-01 | HQ | Wireless controller | Cisco C9800-L | FCL2945003T | 10.20.30.30 | Tier 2 | 2026-02 | No | Replaced AIR-CT3504 Feb 2026 |
| HQ-VGW-01 | HQ | Voice gateway | Cisco VG420 | FLM2708A11C | 10.20.20.5 | Tier 2 | 2023-05 | No | PRI and analog lines |
| ICT-FW-01 | ICT | DR edge firewall | FortiGate 100F | FG100FTK21008562 | 10.30.30.2 | Tier 0 | 2021-09 | No |   |
| ICT-RTR-01 | ICT | DR MPLS router | Cisco ISR 4331 | FDO2214A0LQ | 10.30.30.4 | Tier 1 | 2018-06 | No | Plains Telecom managed CE |
| ICT-SW-01 | ICT | DR core / server switch | Cisco C9300-48T | FOC2541L09R | 10.30.30.10 | Tier 0 | 2021-09 | Yes | Only switch in the cage |
| TNO-RTR-01 | TNO | Site MPLS router | Cisco ISR 1111-8P | FGL2231L0AA | 10.20.51.1 | Tier 2 | 2019-03 | No | Plains Telecom managed CE |
| TNO-SW-01 | TNO | Site access switch | Cisco C9200L-24P | FOC2436Z0T7 | 10.20.51.2 | Tier 2 | 2019-03 | No |   |
| MHK-RTR-01 | MHK | Site MPLS router | Cisco ISR 1111-8P | FGL2231L0AE | 10.20.52.1 | Tier 2 | 2019-03 | No | Plains Telecom managed CE |
| MHK-SW-01 | MHK | Site access switch | Cisco C9200L-24P | FOC2436Z0TC | 10.20.52.2 | Tier 2 | 2019-03 | No |   |
| EMP-RTR-01 | EMP | Site MPLS router | Cisco ISR 1111-8P | FGL2231L0B1 | 10.20.53.1 | Tier 2 | 2019-04 | No | Plains Telecom managed CE |
| EMP-SW-01 | EMP | Site access switch | Cisco C9200L-24P | FOC2436Z0TR | 10.20.53.2 | Tier 2 | 2019-04 | No |   |
| LAW-RTR-01 | LAW | Site MPLS router | Cisco ISR 1111-8P | FGL2231L0B8 | 10.20.54.1 | Tier 2 | 2019-04 | No | Plains Telecom managed CE |
| LAW-SW-01 | LAW | Site access switch | Cisco C9200L-24P | FOC2436Z0U2 | 10.20.54.2 | Tier 2 | 2019-04 | No |   |
| SAL-RTR-01 | SAL | Site MPLS router | Cisco ISR 1111-8P | FGL2231L0C0 | 10.20.55.1 | Tier 1 | 2019-05 | No | Plains Telecom managed CE |
| SAL-SW-01 | SAL | Site access switch | Cisco C9200L-24P | FOC2436Z0U9 | 10.20.55.2 | Tier 1 | 2019-05 | No |   |

**Sheet: Circuits**

| WAN circuits in service |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Circuit ID | Carrier | Type | Bandwidth | A end | Z end | Terminates on | Use | In service | SPOF |
| KF-DIA-20417 | Kaw Fiber | Dedicated Internet | 500/500 Mb | HQ | Internet | HQ-FW-01/02 wan1 | HQ Internet primary | 2021-05 | No |
| PT-DIA-88120 | Plains Telecom | Dedicated Internet | 100/100 Mb | HQ | Internet | HQ-FW-01/02 wan2 | HQ Internet secondary | 2021-05 | No |
| KF-EPL-30655 | Kaw Fiber | Ethernet private line | 200 Mb | HQ | ICT | HQ-CORE-01 / ICT-SW-01 | Replication and DR | 2021-09 | No |
| PT-MPLS-5501 | Plains Telecom | MPLS port | 100 Mb | HQ | MPLS | HQ-RTR-01 | WAN head-end | 2018-06 | Yes |
| PT-MPLS-5502 | Plains Telecom | MPLS port | 20 Mb | TNO | MPLS | TNO-RTR-01 | Site WAN | 2019-03 | Yes |
| PT-MPLS-5503 | Plains Telecom | MPLS port | 20 Mb | MHK | MPLS | MHK-RTR-01 | Site WAN | 2019-03 | Yes |
| PT-MPLS-5504 | Plains Telecom | MPLS port | 10 Mb | EMP | MPLS | EMP-RTR-01 | Site WAN | 2019-04 | Yes |
| PT-MPLS-5505 | Plains Telecom | MPLS port | 20 Mb | LAW | MPLS | LAW-RTR-01 | Site WAN | 2019-04 | Yes |
| PT-MPLS-5506 | Plains Telecom | MPLS port | 20 Mb | SAL | MPLS | SAL-RTR-01 | Site WAN | 2019-05 | Yes |
| PT-MPLS-5507 | Plains Telecom | MPLS port | 50 Mb | ICT | MPLS | ICT-RTR-01 | DR WAN, alternate to EPL | 2021-09 | No |
| HL-BLEND-0092 | Harlow Data Centers | Colo blended Internet | 50/50 Mb | ICT | Internet | ICT-FW-01 wan1 | DR Internet | 2021-09 | No |
| PT-PRI-2207 | Plains Telecom | Voice PRI | 23 ch | HQ | PSTN | HQ-VGW-01 | Phone trunks | 2016-04 | No |

**Sheet: Links**

| Device links in service |   |   |   |   |
|---|---|---|---|---|
| Device | Port | Connects to | Port at far end | Speed |
| HQ-FW-01 | port17 | HQ-CORE-01 | Twe1/0/1 | 1G |
| HQ-FW-02 | port17 | HQ-CORE-02 | Twe2/0/1 | 1G |
| HQ-FW-01 | ha | HQ-FW-02 | ha | 1G |
| HQ-CORE-01 | Hu1/0/25 | HQ-CORE-02 | Hu2/0/25 | 100G |
| HQ-RTR-01 | Gi0/0/1 | HQ-CORE-01 | Twe1/0/3 | 1G |
| HQ-RTR-01 | Gi0/0/2 | HQ-CORE-02 | Twe2/0/3 | 1G |
| HQ-SRV-SW1 | Eth1/47 | HQ-CORE-01 | Twe1/0/5 | 25G |
| HQ-SRV-SW1 | Eth1/48 | HQ-CORE-02 | Twe2/0/5 | 25G |
| HQ-SRV-SW2 | Eth1/47 | HQ-CORE-01 | Twe1/0/6 | 25G |
| HQ-SRV-SW2 | Eth1/48 | HQ-CORE-02 | Twe2/0/6 | 25G |
| HQ-LAB-SW1 | Te1/1/1 | HQ-CORE-01 | Twe1/0/9 | 10G |
| HQ-LAB-SW1 | Te1/1/2 | HQ-CORE-02 | Twe2/0/9 | 10G |
| HQ-DST-SW1 | Te1/1/1 | HQ-CORE-01 | Twe1/0/10 | 10G |
| HQ-DST-SW1 | Te1/1/2 | HQ-CORE-02 | Twe2/0/10 | 10G |
| HQ-ADM-SW1 | Te1/1/1 | HQ-CORE-01 | Twe1/0/11 | 10G |
| HQ-ADM-SW1 | Te1/1/2 | HQ-CORE-02 | Twe2/0/11 | 10G |
| HQ-WLC-01 | Te0/1/0 | HQ-CORE-02 | Twe2/0/13 | 10G |
| HQ-VGW-01 | Gi0/0/0 | HQ-ADM-SW1 | Gi1/0/47 | 1G |
| HQ-ESX-01 | vmnic0 | HQ-SRV-SW1 | Eth1/1 | 25G |
| HQ-ESX-01 | vmnic1 | HQ-SRV-SW2 | Eth1/1 | 25G |
| HQ-ESX-02 | vmnic0 | HQ-SRV-SW1 | Eth1/2 | 25G |
| HQ-ESX-02 | vmnic1 | HQ-SRV-SW2 | Eth1/2 | 25G |
| HQ-ESX-03 | vmnic0 | HQ-SRV-SW1 | Eth1/3 | 25G |
| HQ-ESX-03 | vmnic1 | HQ-SRV-SW2 | Eth1/3 | 25G |
| HQ-SAN-01 | ct0.eth2 | HQ-SRV-SW1 | Eth1/21 | 25G |
| HQ-SAN-01 | ct1.eth2 | HQ-SRV-SW2 | Eth1/21 | 25G |
| HQ-BKP-01 | nic1 | HQ-SRV-SW1 | Eth1/23 | 10G |
| HQ-CORE-01 | Twe1/0/20 | ICT-SW-01 | Gi1/0/48 | 1G |
| ICT-FW-01 | port1 | ICT-SW-01 | Gi1/0/1 | 1G |
| ICT-RTR-01 | Gi0/0/1 | ICT-SW-01 | Gi1/0/2 | 1G |
| ICT-ESX-01 | vmnic0 | ICT-SW-01 | Te1/1/1 | 10G |
| ICT-ESX-02 | vmnic0 | ICT-SW-01 | Te1/1/2 | 10G |
| ICT-SAN-01 | ct0.eth2 | ICT-SW-01 | Te1/1/3 | 10G |
| ICT-BKP-01 | nic1 | ICT-SW-01 | Te1/1/4 | 10G |
| TNO-RTR-01 | Gi0/1/0 | TNO-SW-01 | Gi1/0/24 | 1G |
| MHK-RTR-01 | Gi0/1/0 | MHK-SW-01 | Gi1/0/24 | 1G |
| EMP-RTR-01 | Gi0/1/0 | EMP-SW-01 | Gi1/0/24 | 1G |
| LAW-RTR-01 | Gi0/1/0 | LAW-SW-01 | Gi1/0/24 | 1G |
| SAL-RTR-01 | Gi0/1/0 | SAL-SW-01 | Gi1/0/24 | 1G |

**Sheet: Interfaces**

| Application interfaces in service. Next number: IF-23 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IF ID | From | To | Data | From host | To host | Protocol / port | Frequency |
| IF-01 | LabBridge | HemaTrack | Test results | HQ-LAB-MW01 | HQ-BECS-APP01 | HL7 MLLP, TCP 6661 | Real time |
| IF-02 | HemaTrack | LabBridge | Sample worklists | HQ-BECS-APP01 | HQ-LAB-MW01 | HL7 MLLP, TCP 6662 | Real time |
| IF-03 | HemaTrack | LabelPoint | Component label jobs | HQ-BECS-APP01 | HQ-LBL-01 | TCP 9180 | Real time |
| IF-04 | OrderLink | Meridian Connect | Hospital orders | HQ-ORD-WEB01 | HQ-INT-01 | HTTPS, TCP 8443 | Real time |
| IF-05 | Meridian Connect | HemaTrack | Hospital orders | HQ-INT-01 | HQ-BECS-APP01 | HL7 MLLP, TCP 6671 | Real time |
| IF-06 | HemaTrack | Meridian Connect | Order status, inventory levels | HQ-BECS-APP01 | HQ-INT-01 | HL7 MLLP, TCP 6672 | Real time |
| IF-07 | Meridian Connect | OrderLink | Order status, inventory levels | HQ-INT-01 | HQ-ORD-WEB01 | HTTPS, TCP 443 | Real time |
| IF-08 | DonorDesk | HemaTrack | Donor registrations, appointments | HQ-DON-DB01 | HQ-BECS-DB01 | Oracle DB link, TCP 1521 | Every 5 min |
| IF-09 | HemaTrack | DonorDesk | Deferrals, next eligible date | HQ-BECS-DB01 | HQ-DON-DB01 | ODBC, TCP 1433 | Every 15 min |
| IF-10 | DriveKit | HemaTrack | Mobile collection records | HQ-MOB-01 | HQ-BECS-APP01 | HTTPS, TCP 9443 | On sync |
| IF-11 | DonorDesk | DriveKit | Drive schedules and donor lists | HQ-DON-APP01 | HQ-MOB-01 | SFTP, TCP 22 | Hourly |
| IF-12 | HemaTrack | RouteBoard | Shipments ready for pickup | HQ-BECS-APP01 | HQ-DSP-01 | SFTP, TCP 22 | Every 5 min |
| IF-13 | OrderLink | OrderLink database | Application database | HQ-ORD-WEB01 | HQ-ORD-DB01 | SQL, TCP 1433 | Real time |
| IF-14 | CryoWatch | Telura PBX | Alarm call-outs | HQ-TMP-01 | HQ-PBX-01 | SIP, UDP 5060 | On alarm |
| IF-15 | CryoWatch | Microsoft 365 | Alarm email | HQ-TMP-01 | smtp.office365.com | SMTP TLS, TCP 587 | On alarm |
| IF-16 | DonorDesk | RedRewards | Donation counts for points | HQ-DON-DB01 | HQ-RWD-01 | CSV over SMB, TCP 445 | Nightly |
| IF-17 | RouteBoard | SQL cluster | Application database | HQ-DSP-01 | HQ-SQL-AG | SQL, TCP 1433 | Real time |
| IF-18 | DocuQual | SQL cluster | Application database | HQ-QMS-01 | HQ-SQL-AG | SQL, TCP 1433 | Real time |
| IF-19 | Ledgerline | SQL cluster | Application database | HQ-FIN-01 | HQ-SQL-AG | SQL, TCP 1433 | Real time |
| IF-20 | PayWorks | Ledgerline | Payroll journal | PayWorks cloud | HQ-FIN-01 | SFTP, TCP 22 | Biweekly |
| IF-21 | HemaTrack | Ledgerline | Shipments for billing | HQ-BECS-APP01 | HQ-FIN-01 | SFTP, TCP 22 | Nightly |
| IF-22 | Active Directory | Entra ID | Directory sync | HQ-DC-02 | Entra ID | HTTPS, TCP 443 | Every 30 min |

**Sheet: Sites**

| Sites |   |   |   |   |   |
|---|---|---|---|---|---|
| Code | Site | Address | Type | Subnet | WAN |
| HQ | Headquarters, Testing Lab &amp; Distribution | 2140 SW Belle Ave, Topeka, KS 66614 | HQ | see VLAN list | 2 x DIA, MPLS, EPL to ICT |
| TNO | North Topeka Donor Center | 1907 NW Lower Silver Lake Rd, Topeka, KS 66608 | Donor center | 10.20.51.0/24 | MPLS |
| MHK | Manhattan Donor Center | 1133 Westport Dr, Manhattan, KS 66502 | Donor center | 10.20.52.0/24 | MPLS |
| EMP | Emporia Donor Center | 2512 W 18th Ave, Emporia, KS 66801 | Donor center | 10.20.53.0/24 | MPLS |
| LAW | Lawrence Donor Center | 1711 W 23rd St, Lawrence, KS 66046 | Donor center | 10.20.54.0/24 | MPLS |
| SAL | Salina Depot &amp; Donor Center | 820 E Cloud St, Salina, KS 67401 | Distribution depot | 10.20.55.0/24 | MPLS |
| ICT | DR site - Harlow Data Centers cage 14 | 3405 N Comotara Ct, Wichita, KS 67226 | DR colocation | 10.30.10.0/24 servers, 10.30.30.0/24 mgmt | EPL, MPLS, colo Internet |

**Sheet: VLANs**

| HQ VLANs |   |   |
|---|---|---|
| VLAN | Name | Subnet |
| 10 | Servers | 10.20.10.0/24 |
| 12 | Lab instruments | 10.20.12.0/24 |
| 14 | Staff | 10.20.14.0/23 |
| 18 | Distribution / cold-chain sensors | 10.20.18.0/24 |
| 20 | Voice | 10.20.20.0/24 |
| 30 | Management | 10.20.30.0/24 |
| 40 | DMZ (on HQ-FW) | 10.20.40.0/24 |

**Sheet: Retired**

| Items removed from service |   |   |   |   |   |
|---|---|---|---|---|---|
| Type | Item | Description | Removed | Reference | Register rev |
| Network | HQ-WLC-00 | Cisco AIR-CT3504 wireless controller | 2026-02-12 | CHG-26-0047 | 11 |
| Server | HQ-WSUS-01 | Patch server, replaced by Intune | 2026-01-29 | CHG-26-0022 | 11 |
| Server | HQ-FS-00 | Old file server (Server 2012 R2) | 2025-11-20 | CHG-25-0388 | 10 |
| Circuit | KF-DIA-18802 | Kaw Fiber 200 Mb Internet at HQ | 2021-05-14 | CHG-21-0102 | 2 |
| Application | APP-00 PlasmaTrak | Plasma program tracking, program ended | 2025-09-30 | CHG-25-0341 | 9 |
| Server | HQ-PLS-01 | PlasmaTrak server | 2025-10-09 | CHG-25-0341 | 9 |

**Sheet: Open Items**

| Open items |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Opened | Item | Owner | Status | Closed | Notes |
| OI-04 | 2025-10-14 | HQ-PLS-01 replica still on ICT-SAN-01 after VM was deleted | Rebecca Gomez | Closed | 2025-11-06 | Replica removed |
| OI-05 | 2026-01-13 | HQ-WEB-02 has no named business owner | Matthew Richards | Closed | 2026-01-30 | IT Infrastructure owns it |
| OI-06 | 2026-01-13 | HQ-WSUS-01 powered off, not deleted | Rebecca Gomez | Closed | 2026-02-03 | Deleted |
| OI-07 | 2026-01-13 | HQ-TMP-01 (CryoWatch, Tier 1) has no replica at ICT | Rebecca Gomez | Open |   | Waiting on DR storage space |
| OI-08 | 2026-04-07 | SD-WAN cutovers start in April. Redraw each site as it moves off MPLS | Michael Peterson | Open |   | Order: MHK, EMP, SAL, LAW |

**Sheet: Revisions**

| Revision history |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev | Status as of | Issued | Changes | Prepared | Checked |
| 11 | 2026-03-31 | 2026-04-07 | HQ-WLC-01 replaced, HQ-WSUS-01 removed | BK | MR |
| 10 | 2025-12-31 | 2026-01-13 | HQ-FS-00 removed. Replica status added to A-1 | BK | MR |
| 9 | 2025-09-30 | 2025-10-14 | PlasmaTrak and HQ-PLS-01 removed | BK | MR |
| 8 | 2025-06-30 | 2025-07-15 | No equipment changes. Owners updated | BK | MR |

## change\_tickets\_2026-Q2.csv

[Open the file](inputs/change_tickets_2026-Q2.csv) · CSV table, 8 KB

| Ticket | Opened | Completed | Status | Category | Assigned to | Item | Title | Close notes |
|---|---|---|---|---|---|---|---|---|
| CHG-26-0098 | 2026-03-10 | 2026-04-09 | Closed - Implemented | Network | Michael Peterson | HQ-FW-01, HQ-FW-02 | Replace HQ firewall pair (FortiGate 200E end of support) | New FortiGate 200F pair in, same names, IPs and HA setup. LAN side moved from port17 to 10G on x1, same core ports. WAN1/WAN2 unchanged. Old 200E units wiped and sent for recycling. |
| CHG-26-0104 | 2026-03-17 | 2026-04-02 | Closed - Implemented | Desktop | Rebecca Gomez | Lab PCs | April Windows updates, lab and distribution PCs | 42 of 42 patched. |
| CHG-26-0109 | 2026-03-24 | 2026-04-16 | Closed - Implemented | Network | Michael Peterson | MHK-RTR-01 | Manhattan: move from MPLS to SD-WAN | MHK-FW-01 (FortiGate 40F-3G4G) in, same LAN gateway IP. Primary is Kaw Fiber broadband KF-BB-41102, 300/300, on wan. Backup is Tallgrass Cellular LTE TC-LTE-7710 on the built-in modem, 50 Mb plan. Tunnels up to both HQ-FW and ICT-FW-01 over both circuits. Failover tested. MHK-RTR-01 returned to … |
| CHG-26-0110 | 2026-03-24 | 2026-04-23 | Closed - Implemented | Network | Michael Peterson | EMP-RTR-01 | Emporia: move from MPLS to SD-WAN | EMP-FW-01 (FortiGate 40F-3G4G) in, same LAN gateway IP. Primary is Neosho Valley Cable NV-BB-6038, 200/20, on wan. Backup is Tallgrass LTE TC-LTE-7711, 50 Mb plan. Tunnels to HQ-FW and ICT-FW-01 over both. Failover tested. EMP-RTR-01 returned, PT-MPLS-5504 disconnected 4/24. |
| CHG-26-0115 | 2026-03-30 | 2026-04-26 | Closed - Implemented | Application | Monique Cooper | HQ-LAB-MW01 | LabBridge 5.2 to 6.1 on new server | New VM HQ-LAB-MW02 (10.20.10.26). HL7 feeds to and from HemaTrack moved to the new server, same ports. Lab signed off validation 4/26. HQ-LAB-MW01 shut down same day, delete after 30 days (done 5/26). |
| CHG-26-0119 | 2026-04-02 | 2026-04-14 | Closed - Implemented | Server | Rebecca Gomez | HQ-FS-01 | Add 2 TB to department shares | Disk extended. |
| CHG-26-0122 | 2026-04-06 | 2026-05-07 | Closed - Backed out | Network | Michael Peterson | SAL-RTR-01 | Salina: move from MPLS to SD-WAN | Kaw Fiber handoff KF-BB-41131 had bad light levels and would not hold link. Rolled back at 21:40, SAL-RTR-01 and PT-MPLS-5506 back in service. SAL-FW-01 brought back to HQ. Circuit not accepted. Kaw Fiber to re-splice. Retry under CHG-26-0247. |
| CHG-26-0126 | 2026-04-08 | 2026-04-21 | Closed - Implemented | Server | Rebecca Gomez | HQ-QMS-01 | Upgrade DocuQual server from Server 2016 to Server 2022 | In-place upgrade, no change to name or IP. DocuQual itself stays at 9.1. |
| CHG-26-0130 | 2026-04-13 | 2026-04-28 | Closed - Implemented | Security | Michael Peterson | HQ-FW | Renew wildcard certificate | New cert on HQ-FW, OrderLink and intranet. Expires 4/27/2027. |
| CHG-26-0133 | 2026-04-15 | 2026-06-03 | Closed - Implemented | Network | Michael Peterson | KF-EPL-30655 | HQ to Wichita private line: 200 Mb to 1 Gb | New Kaw Fiber circuit KF-EPL-30811, 1 Gb, same ports on HQ-CORE-01 and ICT-SW-01. KF-EPL-30655 disconnected 6/5. |
| CHG-26-0137 | 2026-04-20 | 2026-05-17 | Closed - Implemented | Application | Monique Cooper | DonorDesk, HQ-DON-APP01, HQ-DON-DB01 | Move DonorDesk to vendor cloud | Live on DonorDesk Cloud 5/17 (vendor hosted). Staff sign in with Entra ID (SAML, 443). The two direct database links with HemaTrack are gone. Registrations and appointments now go DonorDesk Cloud to Meridian Connect over HTTPS 443, every 5 min, then Meridian to HemaTrack as HL7 on 6673. Deferrals … |
| CHG-26-0138 | 2026-04-20 | 2026-05-17 | Closed - Implemented | Application | Monique Cooper | RedRewards, HQ-RWD-01 | Retire RedRewards points store | Points are handled inside DonorDesk Cloud now. Nightly count file stopped. HQ-RWD-01 shut down. |
| CHG-26-0142 | 2026-04-23 |   | Cancelled | Network | Michael Peterson | HQ-LAB-SW1 | Split lab VLAN 12 into two VLANs by instrument vendor | Cancelled 5/5. Lab did not want to revalidate instrument IPs this year. |
| CHG-26-0145 | 2026-04-27 | 2026-05-12 | Closed - Implemented | Desktop | Rebecca Gomez | HQ print devices | Swap 6 office printers at HQ | Done. |
| CHG-26-0151 | 2026-05-01 | 2026-05-21 | Closed - Implemented | Application | Monique Cooper | OrderLink, HQ-ORD-DB01 | Move OrderLink database to the shared SQL cluster | Database restored to HQ-SQL-AG, portal connection string changed, still 1433. Portal down 25 min. HQ-ORD-DB01 shut down 5/21, its replica job removed. VM to be deleted after 30 days. |
| CHG-26-0154 | 2026-05-04 | 2026-05-19 | Closed - Implemented | Network | Michael Peterson | HQ-CORE-01, HQ-CORE-02 | Core switch software update (ISSU) | Both members on 17.12.4. No outage. |
| CHG-26-0158 | 2026-05-06 | 2026-05-28 | Closed - Implemented | Network | Michael Peterson | LAW | Lawrence donor center move, 23rd St to Iowa St | New address 3300 Iowa St, Ste 140, Lawrence 66046. LAW-SW-01 moved over, same subnet. Went straight to SD-WAN: LAW-FW-01 (FortiGate 40F-3G4G), primary Kaw Fiber KF-BB-41127 300/300 on wan, backup Tallgrass LTE TC-LTE-7712, 50 Mb plan. Tunnels to HQ-FW and ICT-FW-01 over both. LAW-RTR-01 returned, … |
| CHG-26-0161 | 2026-05-08 | 2026-05-20 | Closed - Implemented | Desktop | Rebecca Gomez | Intune | New BitLocker policy for drive laptops | 26 of 26 compliant. |
| CHG-26-0166 | 2026-05-13 | 2026-06-04 | Closed - Implemented | Network | Michael Peterson | TNO | Close North Topeka donor center | Last drive 5/30. TNO-RTR-01 returned, PT-MPLS-5502 disconnected 6/5. TNO-SW-01 back to HQ for reuse. Subnet 10.20.51.0/24 released. |
| CHG-26-0169 | 2026-05-15 | 2026-06-09 | Closed - Implemented | Server | Rebecca Gomez | HQ-TMP-01 | Replicate CryoWatch server to Wichita | HQ-TMP-01 added to the replica job after the new DR shelf went in. Failover test boot OK 6/9. |
| CHG-26-0172 | 2026-05-18 | 2026-06-11 | Closed - Implemented | Network | Michael Peterson | JCT | Open Junction City donor center | 1015 W 6th St, Junction City 66441. Site code JCT, subnet 10.20.56.0/24. JCT-FW-01 (FortiGate 40F-3G4G) and JCT-SW-01 (the old TNO-SW-01, reset and renamed). Opened on Tallgrass LTE TC-LTE-7714 only, 100 Mb plan. Tunnels to HQ-FW and ICT-FW-01. Kaw Fiber KF-BB-41140 is on order, due 8/14. |
| CHG-26-0175 | 2026-05-20 | 2026-06-16 | Closed - Implemented | Server | Rebecca Gomez | HQ-ESX-01 | Replace VMware host HQ-ESX-01 | HQ-ESX-04 (Dell R660) added to HQ-PROD, VMs moved, HQ-ESX-01 removed from the cluster and pulled from the rack. |
| CHG-26-0177 | 2026-05-21 | 2026-06-10 | Closed - Implemented | Desktop | Rebecca Gomez | JCT | Set up 9 PCs and 2 label printers for Junction City | Done, ready for opening 6/11. |
| CHG-26-0180 | 2026-05-26 | 2026-06-18 | Closed - Implemented | Network | Michael Peterson | HQ-PBX-01 | Replace Telura PBX with ClearTone Cloud Voice | All phones registered to ClearTone (vendor hosted) over the Internet. CryoWatch call-outs now go straight to ClearTone, SIP over TLS 5061. HQ-PBX-01 shut down and deleted 6/25. PT-PRI-2207 disconnected 6/22. HQ-VGW-01 stays, registered to ClearTone, for the elevator phone and freezer alarm analog … |
| CHG-26-0187 | 2026-06-01 | 2026-06-10 | Closed - Implemented | Application | Monique Cooper | HemaTrack | HemaTrack patch 8.4.1 to 8.4.3 | Vendor patch, validation signed by lab 6/10. |
| CHG-26-0193 | 2026-06-04 | 2026-06-17 | Closed - Implemented | Server | Rebecca Gomez | HQ-DON-APP01, HQ-DON-DB01, HQ-RWD-01 | Delete retired DonorDesk and RedRewards VMs | All three deleted at HQ. DonorDesk replicas at ICT removed too. |
| CHG-26-0199 | 2026-06-08 | 2026-06-23 | Closed - Implemented | Facilities | Michael Peterson | HQ-UPS-01 | Replace UPS batteries, HQ server room | Done, 38 min runtime at current load. |
| CHG-26-0208 | 2026-06-15 | 2026-06-24 | Closed - Implemented | Security | Rebecca Gomez | Admin accounts | Quarterly service account password change | Done. |
| CHG-26-0231 | 2026-06-22 |   | Scheduled | Application | Monique Cooper | HemaTrack | HemaTrack 9.0 upgrade | Planned 7/18, lab validating in test. |
| CHG-26-0247 | 2026-06-29 |   | Scheduled | Network | Michael Peterson | SAL-RTR-01 | Salina: move from MPLS to SD-WAN, second try | Planned 7/16. Kaw Fiber confirms re-splice done 6/26. |

## netmon\_export\_2026-07-01.xlsx

[Open the file](inputs/netmon_export_2026-07-01.xlsx) · Excel workbook, 10 KB

**Sheet: Devices**

| Hostname | Status | Site | Location | Model | Serial | IP address | OS | First seen | Uptime days |
|---|---|---|---|---|---|---|---|---|---|
| HQ-ADM-SW1 | Up | HQ | HQ 1st floor closet | Cisco C9300-48P | FOC2618X0KF | 10.20.30.23 | IOS-XE 17.12.3 | 2023-11-14 | 241 |
| HQ-AP-01 | Up | HQ | HQ ceiling, zone 1 | Cisco C9120AXI | FJC27191137 | 10.20.30.101 |   | 2023-11-14 | 139 |
| HQ-AP-02 | Up | HQ | HQ ceiling, zone 2 | Cisco C9120AXI | FJC27191174 | 10.20.30.102 |   | 2023-11-14 | 139 |
| HQ-AP-03 | Up | HQ | HQ ceiling, zone 3 | Cisco C9120AXI | FJC27191211 | 10.20.30.103 |   | 2023-11-14 | 139 |
| HQ-AP-04 | Up | HQ | HQ ceiling, zone 4 | Cisco C9120AXI | FJC27191248 | 10.20.30.104 |   | 2023-11-14 | 139 |
| HQ-AP-05 | Up | HQ | HQ ceiling, zone 5 | Cisco C9120AXI | FJC27191285 | 10.20.30.105 |   | 2023-11-14 | 139 |
| HQ-AP-06 | Up | HQ | HQ ceiling, zone 6 | Cisco C9120AXI | FJC27191322 | 10.20.30.106 |   | 2023-11-14 | 139 |
| HQ-AP-07 | Up | HQ | HQ ceiling, zone 7 | Cisco C9120AXI | FJC27191359 | 10.20.30.107 |   | 2023-11-14 | 139 |
| HQ-AP-08 | Up | HQ | HQ ceiling, zone 8 | Cisco C9120AXI | FJC27191396 | 10.20.30.108 |   | 2023-11-14 | 139 |
| HQ-BKP-01 | Up | HQ | HQ server room | Dell PowerEdge R740xd2 | 5TW8GN3 | 10.20.30.55 | Windows Server 2022 | 2023-11-14 | 104 |
| HQ-CORE-01 | Up | HQ | HQ server room | Cisco C9500-24Y4C | FCW2533AH2M | 10.20.30.10 | IOS-XE 17.12.4 | 2023-11-14 | 43 |
| HQ-CORE-02 | Up | HQ | HQ server room | Cisco C9500-24Y4C | FCW2533AH3P | 10.20.30.11 | IOS-XE 17.12.4 | 2023-11-14 | 43 |
| HQ-DST-SW1 | Up | HQ | HQ distribution closet | Cisco C9300-24P | FOC2618X1BB | 10.20.30.22 | IOS-XE 17.12.3 | 2023-11-14 | 238 |
| HQ-ESX-02 | Up | HQ | HQ server room | Dell PowerEdge R650 | 9KL2RJ3 | 10.20.30.42 | ESXi 8.0 U3 | 2023-11-14 | 112 |
| HQ-ESX-03 | Up | HQ | HQ server room | Dell PowerEdge R650 | 9KL2RK3 | 10.20.30.43 | ESXi 8.0 U3 | 2023-11-14 | 105 |
| HQ-ESX-04 | Up | HQ | HQ server room | Dell PowerEdge R660 | D6F81Z3 | 10.20.30.44 | ESXi 8.0 U3 | 2026-06-12 | 19 |
| HQ-FW-01 | Up | HQ | HQ server room | FortiGate 200F | FG200FT924903117 | 10.20.30.2 | FortiOS 7.4.8 | 2026-04-09 | 83 |
| HQ-FW-02 | Up | HQ | HQ server room | FortiGate 200F | FG200FT924903126 | 10.20.30.3 | FortiOS 7.4.8 | 2026-04-09 | 83 |
| HQ-LAB-SW1 | Up | HQ | HQ testing lab closet | Cisco C9300-48P | FOC2618X0JD | 10.20.30.21 | IOS-XE 17.12.3 | 2023-11-14 | 241 |
| HQ-LAB-SW2 | Up | HQ | HQ lab annex, bench 4 (VLAN 12) | Cisco C9300-24P | FOC2716Y2QE | 10.20.30.24 | IOS-XE 17.12.3 | 2026-05-20 | 42 |
| HQ-RTR-01 | Up | HQ | HQ server room | Cisco ISR 4331 | FDO2214A0KX | 10.20.30.4 | IOS-XE 17.9.4 | 2023-11-14 | 241 |
| HQ-SAN-01 | Up | HQ | HQ server room | Pure FlashArray //X20 | PCHFL2210A3C | 10.20.30.50 | Purity 6.6.10 | 2023-11-14 | 112 |
| HQ-SRV-SW1 | Up | HQ | HQ server room | Nexus 93180YC-FX | FDO24120RKA | 10.20.30.12 | NX-OS 10.3(5) | 2023-11-14 | 241 |
| HQ-SRV-SW2 | Up | HQ | HQ server room | Nexus 93180YC-FX | FDO24120RLC | 10.20.30.13 | NX-OS 10.3(5) | 2023-11-14 | 235 |
| HQ-UPS-01 | Up | HQ | HQ server room | APC SRT10KRMXLT | AS2139170552 | 10.20.30.90 |   | 2023-11-14 | 300 |
| HQ-VGW-01 | Up | HQ | HQ server room | Cisco VG420 | FLM2708A11C | 10.20.20.5 | IOS-XE 17.9.4 | 2023-11-14 | 237 |
| HQ-WLC-01 | Up | HQ | HQ server room | Cisco C9800-L | FCL2945003T | 10.20.30.30 | IOS-XE 17.12.3 | 2026-02-12 | 139 |
| ICT-BKP-01 | Up | ICT | Harlow cage 14, Wichita | Dell PowerEdge R740xd2 | 5TW8GP3 | 10.30.30.55 | Windows Server 2022 | 2023-11-14 | 106 |
| ICT-ESX-01 | Up | ICT | Harlow cage 14, Wichita | Dell PowerEdge R650 | B2N7PK3 | 10.30.30.41 | ESXi 8.0 U3 | 2023-11-14 | 113 |
| ICT-ESX-02 | Up | ICT | Harlow cage 14, Wichita | Dell PowerEdge R650 | B2N7PL3 | 10.30.30.42 | ESXi 8.0 U3 | 2023-11-14 | 104 |
| ICT-FW-01 | Up | ICT | Harlow cage 14, Wichita | FortiGate 100F | FG100FTK21008562 | 10.30.30.2 | FortiOS 7.4.8 | 2023-11-14 | 235 |
| ICT-RTR-01 | Up | ICT | Harlow cage 14, Wichita | Cisco ISR 4331 | FDO2214A0LQ | 10.30.30.4 | IOS-XE 17.9.4 | 2023-11-14 | 239 |
| ICT-SAN-01 | Up | ICT | Harlow cage 14, Wichita | Pure FlashArray //C20 | PCHFL2210B7E | 10.30.30.50 | Purity 6.6.10 | 2023-11-14 | 110 |
| ICT-SW-01 | Up | ICT | Harlow cage 14, Wichita | Cisco C9300-48T | FOC2541L09R | 10.30.30.10 | IOS-XE 17.12.3 | 2023-11-14 | 240 |
| SAL-RTR-01 | Up | SAL | Salina depot | Cisco ISR 1111-8P | FGL2231L0C0 | 10.20.55.1 | IOS-XE 17.9.4 | 2023-11-14 | 55 |
| SAL-SW-01 | Up | SAL | Salina depot | Cisco C9200L-24P | FOC2436Z0U9 | 10.20.55.2 | IOS-XE 17.9.5 | 2023-11-14 | 236 |
| MHK-FW-01 | Up | MHK | Manhattan | FortiGate 40F-3G4G | FG40F3TK25007731 | 10.20.52.1 | FortiOS 7.4.8 | 2026-04-16 | 76 |
| MHK-SW-01 | Up | MHK | Manhattan | Cisco C9200L-24P | FOC2436Z0TC | 10.20.52.2 | IOS-XE 17.9.5 | 2023-11-14 | 237 |
| EMP-FW-01 | Up | EMP | Emporia | FortiGate 40F-3G4G | FG40F3TK25007748 | 10.20.53.1 | FortiOS 7.4.8 | 2026-04-23 | 69 |
| EMP-SW-01 | Up | EMP | Emporia | Cisco C9200L-24P | FOC2436Z0TR | 10.20.53.2 | IOS-XE 17.9.5 | 2023-11-14 | 239 |
| LAW-FW-01 | Up | LAW | Lawrence, Iowa St | FortiGate 40F-3G4G | FG40F3TK25007802 | 10.20.54.1 | FortiOS 7.4.8 | 2026-05-28 | 34 |
| LAW-SW-01 | Up | LAW | Lawrence, Iowa St | Cisco C9200L-24P | FOC2436Z0U2 | 10.20.54.2 | IOS-XE 17.9.5 | 2023-11-14 | 34 |
| JCT-FW-01 | Up | JCT | Junction City | FortiGate 40F-3G4G | FG40F3TK25007819 | 10.20.56.1 | FortiOS 7.4.8 | 2026-06-11 | 20 |
| JCT-SW-01 | Up | JCT | Junction City | Cisco C9200L-24P | FOC2436Z0T7 | 10.20.56.2 | IOS-XE 17.9.5 | 2026-06-11 | 20 |

**Sheet: Neighbors**

| Local device | Local port | Remote device | Remote port | Speed |
|---|---|---|---|---|
| EMP-FW-01 | lan1 | EMP-SW-01 | Gi1/0/24 | 1G |
| HQ-ADM-SW1 | Te1/1/1 | HQ-CORE-01 | Twe1/0/11 | 10G |
| HQ-ADM-SW1 | Te1/1/2 | HQ-CORE-02 | Twe2/0/11 | 10G |
| HQ-AP-01 | Gi0 | HQ-LAB-SW1 | Gi1/0/11 | 1G |
| HQ-AP-02 | Gi0 | HQ-DST-SW1 | Gi1/0/12 | 1G |
| HQ-AP-03 | Gi0 | HQ-ADM-SW1 | Gi1/0/13 | 1G |
| HQ-AP-04 | Gi0 | HQ-LAB-SW1 | Gi1/0/14 | 1G |
| HQ-AP-05 | Gi0 | HQ-DST-SW1 | Gi1/0/15 | 1G |
| HQ-AP-06 | Gi0 | HQ-ADM-SW1 | Gi1/0/16 | 1G |
| HQ-AP-07 | Gi0 | HQ-LAB-SW1 | Gi1/0/17 | 1G |
| HQ-AP-08 | Gi0 | HQ-DST-SW1 | Gi1/0/18 | 1G |
| HQ-BKP-01 | nic1 | HQ-SRV-SW1 | Eth1/23 | 10G |
| HQ-CORE-01 | Hu1/0/25 | HQ-CORE-02 | Hu2/0/25 | 100G |
| HQ-CORE-01 | Twe1/0/20 | ICT-SW-01 | Gi1/0/48 | 1G |
| HQ-DST-SW1 | Te1/1/1 | HQ-CORE-01 | Twe1/0/10 | 10G |
| HQ-DST-SW1 | Te1/1/2 | HQ-CORE-02 | Twe2/0/10 | 10G |
| HQ-ESX-02 | vmnic0 | HQ-SRV-SW1 | Eth1/2 | 25G |
| HQ-ESX-02 | vmnic1 | HQ-SRV-SW2 | Eth1/2 | 25G |
| HQ-ESX-03 | vmnic0 | HQ-SRV-SW1 | Eth1/3 | 25G |
| HQ-ESX-03 | vmnic1 | HQ-SRV-SW2 | Eth1/3 | 25G |
| HQ-ESX-04 | vmnic0 | HQ-SRV-SW1 | Eth1/4 | 25G |
| HQ-ESX-04 | vmnic1 | HQ-SRV-SW2 | Eth1/4 | 25G |
| HQ-FW-01 | ha | HQ-FW-02 | ha | 1G |
| HQ-FW-01 | x1 | HQ-CORE-01 | Twe1/0/1 | 10G |
| HQ-FW-02 | x1 | HQ-CORE-02 | Twe2/0/1 | 10G |
| HQ-LAB-SW1 | Te1/1/1 | HQ-CORE-01 | Twe1/0/9 | 10G |
| HQ-LAB-SW1 | Te1/1/2 | HQ-CORE-02 | Twe2/0/9 | 10G |
| HQ-LAB-SW2 | Gi1/0/24 | HQ-LAB-SW1 | Gi1/0/46 | 1G |
| HQ-RTR-01 | Gi0/0/1 | HQ-CORE-01 | Twe1/0/3 | 1G |
| HQ-RTR-01 | Gi0/0/2 | HQ-CORE-02 | Twe2/0/3 | 1G |
| HQ-SAN-01 | ct0.eth2 | HQ-SRV-SW1 | Eth1/21 | 25G |
| HQ-SAN-01 | ct1.eth2 | HQ-SRV-SW2 | Eth1/21 | 25G |
| HQ-SRV-SW1 | Eth1/47 | HQ-CORE-01 | Twe1/0/5 | 25G |
| HQ-SRV-SW1 | Eth1/48 | HQ-CORE-02 | Twe2/0/5 | 25G |
| HQ-SRV-SW2 | Eth1/47 | HQ-CORE-01 | Twe1/0/6 | 25G |
| HQ-SRV-SW2 | Eth1/48 | HQ-CORE-02 | Twe2/0/6 | 25G |
| HQ-VGW-01 | Gi0/0/0 | HQ-ADM-SW1 | Gi1/0/47 | 1G |
| HQ-WLC-01 | Te0/1/0 | HQ-CORE-02 | Twe2/0/13 | 10G |
| ICT-BKP-01 | nic1 | ICT-SW-01 | Te1/1/4 | 10G |
| ICT-ESX-01 | vmnic0 | ICT-SW-01 | Te1/1/1 | 10G |
| ICT-ESX-02 | vmnic0 | ICT-SW-01 | Te1/1/2 | 10G |
| ICT-FW-01 | port1 | ICT-SW-01 | Gi1/0/1 | 1G |
| ICT-RTR-01 | Gi0/0/1 | ICT-SW-01 | Gi1/0/2 | 1G |
| ICT-SAN-01 | ct0.eth2 | ICT-SW-01 | Te1/1/3 | 10G |
| JCT-FW-01 | lan1 | JCT-SW-01 | Gi1/0/24 | 1G |
| LAW-FW-01 | lan1 | LAW-SW-01 | Gi1/0/24 | 1G |
| MHK-FW-01 | lan1 | MHK-SW-01 | Gi1/0/24 | 1G |
| SAL-RTR-01 | Gi0/1/0 | SAL-SW-01 | Gi1/0/24 | 1G |

## vcenter\_vm\_export\_2026-07-01.csv

[Open the file](inputs/vcenter_vm_export_2026-07-01.csv) · CSV table, 5 KB

| VM | Powerstate | Template | CPUs | Memory MB | Disk GB | Primary IP Address | OS | Creation date | Host | Cluster | Datastore | Annotation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HQ-BECS-APP01 | poweredOn | False | 8 | 32768 | 300 | 10.20.10.21 | Windows Server 2019 | 2020-11-23 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS1 | HemaTrack application server |
| HQ-BECS-DB01 | poweredOn | False | 12 | 98304 | 1800 | 10.20.10.22 | Oracle Linux 8 | 2020-11-04 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS1 | HemaTrack Oracle database |
| HQ-BECS-TST01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.121 | Windows Server 2019 | 2025-12-08 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS1 | HemaTrack TEST |
| HQ-BI-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.58 | Windows Server 2022 | 2026-05-19 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS2 | Power BI data gateway, reads Ledgerline db on HQ-SQL-AG. For M Tesfaye. RG 5/19 |
| HQ-DC-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.11 | Windows Server 2022 | 2022-12-13 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS2 | AD / DNS / DHCP |
| HQ-DC-02 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.12 | Windows Server 2022 | 2022-12-07 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | AD / DNS / DHCP, Entra Connect |
| HQ-DSP-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.48 | Windows Server 2019 | 2021-03-19 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | RouteBoard dispatch server |
| HQ-FIN-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.53 | Windows Server 2019 | 2020-07-16 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS2 | Ledgerline application server |
| HQ-FS-01 | poweredOn | False | 4 | 16384 | 8200 | 10.20.10.55 | Windows Server 2022 | 2023-04-05 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | File server |
| HQ-INT-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.31 | Red Hat Enterprise Linux 8 | 2021-06-21 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS2 | Meridian Connect interface engine |
| HQ-LAB-MW02 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.26 | Windows Server 2022 | 2026-04-03 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | LabBridge 6.1 - CHG-26-0115 |
| HQ-LBL-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.28 | Windows Server 2019 | 2020-11-05 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | LabelPoint ISBT 128 label server |
| HQ-MOB-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.44 | Windows Server 2019 | 2021-08-04 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS2 | DriveKit sync server |
| HQ-MON-01 | poweredOn | False | 4 | 16384 | 400 | 10.20.10.61 | Ubuntu 22.04 LTS | 2023-11-16 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS2 | Network monitoring |
| HQ-ORD-DB01 | poweredOff | False | 4 | 16384 | 200 |   | Windows Server 2016 | 2018-05-06 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS2 | OLD OrderLink DB - off 5/21/26 - CHG-26-0151 |
| HQ-ORD-WEB01 | poweredOn | False | 4 | 16384 | 200 | 10.20.40.21 | Windows Server 2019 | 2021-06-20 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS2 | OrderLink web portal |
| HQ-QMS-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.51 | Windows Server 2022 | 2018-09-09 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS2 | DocuQual document control |
| HQ-SQL-01 | poweredOn | False | 8 | 65536 | 1400 | 10.20.10.35 | Windows Server 2022 | 2023-08-04 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS1 | Shared SQL Server 2022, AG node 1 |
| HQ-SQL-02 | poweredOn | False | 8 | 65536 | 1400 | 10.20.10.36 | Windows Server 2022 | 2023-08-05 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS2 | Shared SQL Server 2022, AG node 2 |
| HQ-TMP-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.46 | Windows Server 2019 | 2021-02-14 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | CryoWatch monitoring server |
| HQ-VC-01 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.65 | VMware Photon OS | 2022-09-15 | HQ-ESX-04 | HQ-PROD | HQ-SAN-01-DS2 | vCenter |
| HQ-WEB-02 | poweredOn | False | 4 | 16384 | 200 | 10.20.10.63 | Windows Server 2019 | 2021-12-10 | HQ-ESX-02 | HQ-PROD | HQ-SAN-01-DS2 | Intranet |
| TMPL-WS2022 | poweredOff | True | 4 | 16384 | 200 |   | Windows Server 2022 | 2024-02-14 | HQ-ESX-03 | HQ-PROD | HQ-SAN-01-DS2 | Template, patched 6/2026 |
| HQ-BECS-APP01\_replica | poweredOff | False | 8 | 32768 | 300 |   | Windows Server 2019 | 2023-01-24 | ICT-ESX-01 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-BECS-APP01. Last restore point 2026-07-01 01:00 |
| HQ-BECS-DB01\_replica | poweredOff | False | 12 | 98304 | 1800 |   | Oracle Linux 8 | 2023-01-24 | ICT-ESX-02 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-BECS-DB01. Last restore point 2026-07-01 01:13 |
| HQ-INT-01\_replica | poweredOff | False | 4 | 16384 | 200 |   | Red Hat Enterprise Linux 8 | 2023-01-24 | ICT-ESX-02 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-INT-01. Last restore point 2026-07-01 02:05 |
| HQ-LAB-MW01\_replica | poweredOff | False | 4 | 16384 | 200 |   | Windows Server 2012 R2 | 2023-01-24 | ICT-ESX-01 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-LAB-MW01. Last restore point 2026-04-26 01:07 |
| HQ-LBL-01\_replica | poweredOff | False | 4 | 16384 | 200 |   | Windows Server 2019 | 2023-01-24 | ICT-ESX-02 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-LBL-01. Last restore point 2026-07-01 02:39 |
| HQ-ORD-WEB01\_replica | poweredOff | False | 4 | 16384 | 200 |   | Windows Server 2019 | 2023-01-24 | ICT-ESX-01 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-ORD-WEB01. Last restore point 2026-07-01 02:52 |
| HQ-TMP-01\_replica | poweredOff | False | 4 | 16384 | 200 |   | Windows Server 2019 | 2026-06-09 | ICT-ESX-01 | ICT-DR | ICT-SAN-01-DS1 | Replica of HQ-TMP-01. Last restore point 2026-07-01 03:18 |
| ICT-DC-03 | poweredOn | False | 4 | 16384 | 200 | 10.30.10.11 | Windows Server 2022 | 2023-01-17 | ICT-ESX-01 | ICT-DR | ICT-SAN-01-DS1 | AD / DNS at DR site |
