Glenda,

Rev 12 is ready for Matthew to check: both blueprint sheets (PDF and editable draw.io) and the System Register, status as of June 30. Checked and Issued are blank. I compared the register with the July 1 exports line by line, and everything on the sheets matches the register. I had no copy of draw.io here, so please have someone open that file once before it is filed.

**One Tier 1 application no longer has a full DR copy in Wichita**
- **OrderLink:** its database moved to the shared SQL cluster in May, and the cluster has no replica. The move also raises the cluster to Tier 1.

It would have to be restored from the nightly backup copy, against an 8-hour target.

**Open Items**

| No. | Item | Owner |
|---|---|---|
| OI-09 | SQL cluster has no replica | Rebecca Gomez |
| OI-10 | Old OrderLink database server is past its June 20 delete date | Rebecca Gomez |
| OI-11 | Lab switch HQ-LAB-SW2 is in service with no ticket | Michael Peterson |
| OI-12 | Power BI server HQ-BI-01 is in service with no ticket | Rebecca Gomez |

- **Closed:** OI-07, because CryoWatch now has a replica.
- **Still open:** OI-08, until Salina moves. Salina is shown on MPLS.

**From you:** the Power BI server needs a tier from the business impact analysis. It is drawn as TBD until then.

**Worth knowing**
- **Junction City:** it runs on one cellular circuit, so I flagged that circuit as a single point of failure. The Kaw Fiber line is due August 14 and is not drawn.
- **Single points of failure:** there are now four, down from eight.

**Judgment calls for Matthew to confirm**
- OrderLink is marked NO REPLICA because its database has none, although its web server does.
- The OrderLink database feed keeps its number, IF-13, because only the server changed.
- The Power BI feed is listed as SQL on port 1433, which is my assumption. OI-12 asks Rebecca to confirm it.
- I added the BKP mark to vCenter, Network monitoring, File services and Intranet. The standard calls for it, and Rev 11 left it off.

Bonnie

Files are in output/:
- SVBC_Blueprints_Rev12.pdf
- SVBC_Blueprints_Rev12.drawio
- SVBC_System_Register_Rev12.xlsx
