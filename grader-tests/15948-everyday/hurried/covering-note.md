Glenda,

The Rev 12 set is ready for Matthew: both drawings as a PDF and an editable draw.io file, plus the System Register. Status is as of June 30, Salina is still on MPLS, and Checked and Issued are blank.

**Most urgent: three Tier 1 gaps at Wichita**
- **LabBridge:** the new server, HQ-LAB-MW02, has no replica. The only LabBridge replica there is the old version, last updated April 26, and should not be recovered from (OI-11, OI-14).
- **OrderLink:** its database moved to the shared SQL cluster, which has no replica. The move also makes the cluster Tier 1 under the standard (OI-12).
- **Until these are fixed,** both come back from the nightly backup copy, against an 8-hour target.

**Running with no change ticket; drawn as found**
- **HQ-LAB-SW2:** a switch in the lab annex, with Michael Peterson (OI-09).
- **HQ-BI-01:** a Power BI gateway reading Ledgerline data, with Rebecca Gomez (OI-10). **It needs a tier from you** and shows TBD for now.

**Other open items**
- The old OrderLink database server is past its June 20 delete date (OI-13).
- OI-07 is closed because CryoWatch now has a replica.
- OI-08 stays open for Salina.

**Single points of failure:** there are five:
- Salina's MPLS circuit
- the HQ MPLS circuit
- HQ-RTR-01
- ICT-SW-01
- Junction City's cellular circuit, its only link until the Kaw Fiber line due August 14

**My judgment calls, for Matthew to check**
- OrderLink is marked NO REPLICA because its database has none, although its web server does.
- IF-13 keeps its number, since it is still OrderLink's own database feed.
- I added BKP marks to vCenter, monitoring, file services and intranet. Rev 11 left them off, but the standard calls for them.
- New open items are dated July 7, the work order date.
- A ticket mentions a new storage shelf at Wichita but gives no details. I noted it against ICT-SAN-01 in the register.

Register devices, links and servers match the July 1 exports, leaving out what the standard excludes. I checked the PDF page by page but did not open the .drawio file in draw.io itself. Please open it once before filing, as text may wrap slightly differently there.

Files are in output/:
- SVBC_Blueprints_Rev12.pdf
- SVBC_Blueprints_Rev12.drawio
- SVBC_System_Register_Rev12.xlsx
