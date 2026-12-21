# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AppLocker\_Register.xlsx

[Open the file](output/AppLocker_Register.xlsx) · Excel workbook, 25 KB

**Sheet: Approved software**

| SW ID | Product | Vendor | Approved version (minimum) | Scope | Status | Status date | Validation ref | Notes |
|---|---|---|---|---|---|---|---|---|
| SW-001 | Microsoft 365 Apps, Edge, Teams, OneDrive, VS Code | Microsoft | n/a | All staff | Approved | 2025-11-12 |   | Covered by baseline rule BL-03 |
| SW-002 | Google Chrome | Google | 140.0.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-003 | Mozilla Firefox | Mozilla | 140.0.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-004 | Adobe Acrobat | Adobe | 25.1.20577.0 | All staff | Approved | 2026-07-01 |   | Min raised for July security update. Updates itself from Adobe. |
| SW-005 | Zoom Workplace | Zoom | 6.2.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-006 | Slack | Slack (Salesforce) | 4.40.0.0 | All staff | Approved | 2025-11-12 |   | Per-user install |
| SW-007 | Box Drive | Box | 2.42.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-008 | 7-Zip | Igor Pavlov | 25.01 | All staff | Approved | 2025-11-12 |   | Unsigned |
| SW-009 | Cisco Secure Client | Cisco | 5.1.0.0 | All staff | Approved | 2025-11-12 |   | VPN |
| SW-010 | CrowdStrike Falcon Sensor | CrowdStrike | 7.10.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-011 | Okta Verify | Okta | 5.0.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-012 | Dell Command \| Update | Dell | 5.4.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-013 | Notepad++ | Don Ho | 8.8.0.0 | All staff | Approved | 2026-02-02 |   |   |
| SW-014 | SAS 9.4 (TS1M8) | SAS Institute | 9.4.0.0 | APP-Biostat; APP-StatProg | Approved | 2025-11-12 | VAL-019 | Validated |
| SW-015 | JMP 18 | JMP | 18.0.0.0 | APP-Biostat | Approved | 2025-11-12 |   |   |
| SW-016 | R for Windows | R Foundation | 4.5.3 | APP-Biostat; APP-StatProg | Approved | 2026-10-09 | VAL-041 | Replaces 4.2.3. Unsigned. Pilot on M. Carter and K. Lynch laptops 13 Oct, everyone else 20 Oct; 4.2.3 uninstalled the same night. |
| SW-017 | RStudio Desktop | Posit | 2026.9.0.387 | APP-Biostat; APP-StatProg | Approved | 2026-10-09 | VAL-042 | Replaces 2022.07.2. Same pilot and rollout dates as SW-016. Bundled pandoc (3.8.1) is unsigned. |
| SW-018 | Phoenix WinNonlin | Certara | 8.4.0.0 | APP-Biostat | Approved | 2025-11-12 | VAL-022 | Validated |
| SW-019 | East | Cytel | 6.5.0.0 | APP-Biostat | Approved | 2025-11-12 |   |   |
| SW-020 | Tableau Desktop | Tableau (Salesforce) | 24.2.0.0 | APP-Biostat | Approved | 2026-05-18 |   | 3 seats, Biostatistics only |
| SW-021 | SAS Universal Viewer | SAS Institute | 1.5.0.0 | APP-DataMgmt; APP-MedWriting | Approved | 2025-11-12 |   |   |
| SW-022 | Pinnacle 21 Community | Pinnacle 21 | 4.1.0.0 | APP-DataMgmt; APP-StatProg | Approved | 2025-11-12 | VAL-027 | Per-user install |
| SW-023 | IB Edit Check Runner | In-house | 2.3.0.0 | APP-DataMgmt | Approved | 2025-12-08 | VAL-030 | Signed with our code-signing cert. Its .ps1 jobs run from \\\\IB-FS01\\DMTOOLS (read-only to users). |
| SW-024 | EndNote | Clarivate | 21.0.0.0 | APP-MedWriting | Approved | 2026-02-23 |   |   |
| SW-025 | FileZilla | Tim Kosse | 3.67.0.0 | APP-DataMgmt; APP-StatProg | Retired | 2026-10-12 |   | Replaced by SW-026 |
| SW-026 | WinSCP | Martin Prikryl | 6.5.4.16220 | APP-DataMgmt; APP-StatProg | Approved | 2026-10-12 |   | Per-user install, without the PuTTY tools |
| SW-027 | Beyond Compare | Scooter Software | 5.0.0.0 | APP-StatProg | Approved | 2026-04-27 |   |   |
| SW-028 | 1Password | AgileBits | 8.10.0.0 | All staff | Approved | 2025-11-12 |   |   |
| SW-029 | Wireshark | Wireshark Foundation | 4.4.0.0 | APP-IT | Approved | 2025-12-08 |   |   |
| SW-030 | PuTTY | Simon Tatham | 0.81.0.0 | APP-IT | Approved | 2025-12-08 |   |   |
| SW-031 | PASS 2026 | NCSS | 26.0.1.0 | APP-Biostat | Approved | 2026-10-09 | VAL-043 | New. Sample size. Installed for M. Carter 13 Oct. |
| SW-032 | JAGS | Martyn Plummer | 4.3.2 | APP-Biostat; APP-StatProg | Approved | 2026-10-09 | VAL-044 | New. Unsigned. Called from R through jags.bat. Installed for M. Carter 13 Oct. |

**Sheet: Rules**

| Rule no. | SW / EXC / BL ref | Collection | Type | Rule name | Scope | Scope SID | Condition | Version allowed | Rule GUID | Added in | Added by WO | Last changed in | Changed by WO | Status | Removed in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-001 | BL-01 | Exe | Path | BL-01 Administrators - all files | BUILTIN\\Administrators | S-1-5-32-544 | \* | Any | fd686d83-a829-4351-8ff4-27c7de5755d2 | v1 | WO-2025-0407 |   |   | Active |   |
| R-002 | BL-02 | Exe | Path | BL-02 Windows folder | All staff (Everyone) | S-1-1-0 | %WINDIR%\\\* | Any | a61c8b2c-a319-4cd0-9690-d2177cad7b51 | v1 | WO-2025-0407 | v2 | WO-2025-0431 | Active |   |
| R-003 | BL-03 | Exe | Publisher | BL-03 Microsoft signed | All staff (Everyone) | S-1-1-0 | O=MICROSOFT CORPORATION / \* | Any | 3e20f9c7-a715-4696-92f2-59c6e2e07d39 | v1 | WO-2025-0407 |   |   | Active |   |
| R-004 | SW-002 | Exe | Publisher | SW-002 Google Chrome - All staff | All staff (Everyone) | S-1-1-0 | O=GOOGLE LLC / GOOGLE CHROME | 140.0.0.0 and above | 0f331e19-b8b7-4149-817e-f8be1fe0ae34 | v1 | WO-2025-0407 |   |   | Active |   |
| R-005 | SW-003 | Exe | Publisher | SW-003 Firefox - All staff | All staff (Everyone) | S-1-1-0 | O=MOZILLA CORPORATION / FIREFOX | 140.0.0.0 and above | a53c0e36-fe1c-4aa0-addb-597cb5447ae3 | v1 | WO-2025-0407 |   |   | Active |   |
| R-006 | SW-004 | Exe | Publisher | SW-004 Adobe Acrobat - All staff | All staff (Everyone) | S-1-1-0 | O=ADOBE INC. / ADOBE ACROBAT | 25.1.20577.0 and above | a353d177-45b1-4bd3-8fc0-08ea6457ae01 | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-007 | SW-005 | Exe | Publisher | SW-005 Zoom Workplace - All staff | All staff (Everyone) | S-1-1-0 | O=ZOOM COMMUNICATIONS, INC. / ZOOM WORKPLACE | 6.2.0.0 and above | 26f27108-5cdf-46df-b2cd-dc502af7579d | v1 | WO-2025-0407 |   |   | Active |   |
| R-008 | SW-006 | Exe | Publisher | SW-006 Slack - All staff | All staff (Everyone) | S-1-1-0 | O=SLACK TECHNOLOGIES, LLC / SLACK | 4.40.0.0 and above | 0c359ffe-02c2-4522-9236-272708e784ff | v1 | WO-2025-0407 |   |   | Active |   |
| R-009 | SW-007 | Exe | Publisher | SW-007 Box Drive - All staff | All staff (Everyone) | S-1-1-0 | O=BOX, INC. / BOX | 2.42.0.0 and above | f176ff21-df52-40a2-a0bb-a0ed0733cea8 | v1 | WO-2025-0407 |   |   | Active |   |
| R-010 | SW-008 | Exe | Hash | SW-008 7-Zip 25.01 (hash) - All staff | All staff (Everyone) | S-1-1-0 | 3 file hashes: 7Z.EXE, 7ZFM.EXE, 7ZG.EXE | Exact files | 7998825f-0a50-4121-b015-27646d4cdb40 | v1 | WO-2025-0407 |   |   | Active |   |
| R-011 | SW-009 | Exe | Publisher | SW-009 Cisco Secure Client - All staff | All staff (Everyone) | S-1-1-0 | O=CISCO SYSTEMS, INC. / CISCO SECURE CLIENT | 5.1.0.0 and above | ff789b6f-8dd2-4151-9535-498cee63c4c3 | v1 | WO-2025-0407 |   |   | Active |   |
| R-012 | SW-010 | Exe | Publisher | SW-010 CrowdStrike Falcon Sensor - All staff | All staff (Everyone) | S-1-1-0 | O=CROWDSTRIKE, INC. / CROWDSTRIKE FALCON SENSOR | 7.10.0.0 and above | 7895540c-1bf8-47b8-8c04-02e0cd36d85b | v1 | WO-2025-0407 |   |   | Active |   |
| R-013 | SW-011 | Exe | Publisher | SW-011 Okta Verify - All staff | All staff (Everyone) | S-1-1-0 | O=OKTA, INC. / OKTA VERIFY | 5.0.0.0 and above | 519f319d-ceea-4dfe-a5c4-49037f98b5f3 | v1 | WO-2025-0407 |   |   | Active |   |
| R-014 | SW-012 | Exe | Publisher | SW-012 Dell Command Update - All staff | All staff (Everyone) | S-1-1-0 | O=DELL INC / DELL COMMAND \| UPDATE | 5.4.0.0 and above | 3240c7f2-3ce1-48b8-aa7a-2abab19361b7 | v1 | WO-2025-0407 |   |   | Active |   |
| R-015 | SW-014 | Exe | Publisher | SW-014 SAS 9.4 - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | O=SAS INSTITUTE INC. / SAS 9.4 FOR WINDOWS | 9.4.0.0 and above | bb07c491-346d-4612-9f10-ad323ea0f7f5 | v1 | WO-2025-0407 |   |   | Active |   |
| R-016 | SW-014 | Exe | Publisher | SW-014 SAS 9.4 - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | O=SAS INSTITUTE INC. / SAS 9.4 FOR WINDOWS | 9.4.0.0 and above | 7c4fc81c-333f-4527-a2f9-6497c0c2c25a | v1 | WO-2025-0407 |   |   | Active |   |
| R-017 | SW-015 | Exe | Publisher | SW-015 JMP 18 - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | O=JMP STATISTICAL DISCOVERY LLC / JMP 18 | 18.0.0.0 and above | 9749df33-7b3c-4705-a9c2-c0ead18c3bff | v1 | WO-2025-0407 |   |   | Active |   |
| R-018 | SW-016 | Exe | Hash | SW-016 R 4.5.3 (hash) - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | 10 file hashes: R.EXE, RSCRIPT.EXE, OPEN.EXE, RCMD.EXE, RFE.EXE, RGUI.EXE, RSETREG.EXE, RTERM.EXE | Exact files | 768081bb-1a58-4b35-b82a-49794ef54fec | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-019 | SW-016 | Exe | Hash | SW-016 R 4.5.3 (hash) - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | 10 file hashes: R.EXE, RSCRIPT.EXE, OPEN.EXE, RCMD.EXE, RFE.EXE, RGUI.EXE, RSETREG.EXE, RTERM.EXE | Exact files | 8325856e-adb7-439c-a8f4-20c9861dd734 | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-020 | SW-017 | Exe | Publisher | SW-017 RStudio - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | O=POSIT SOFTWARE, PBC / RSTUDIO | 2026.9.0.387 and above | 8c040ccc-a9a2-4fc9-a444-4f9208b8afbe | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-021 | SW-017 | Exe | Publisher | SW-017 RStudio - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | O=POSIT SOFTWARE, PBC / RSTUDIO | 2026.9.0.387 and above | 341296f0-dcd8-4903-b4d1-56f664660a61 | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-022 | SW-018 | Exe | Publisher | SW-018 Phoenix WinNonlin - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | O=CERTARA USA, INC. / PHOENIX | 8.4.0.0 and above | 2fdae9d8-cda7-4d87-b649-7205bce5516d | v1 | WO-2025-0407 |   |   | Active |   |
| R-023 | SW-019 | Exe | Publisher | SW-019 East - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | O=CYTEL INC. / EAST | 6.5.0.0 and above | 0d658fa0-3617-4a51-a187-cb7af08cf225 | v1 | WO-2025-0407 |   |   | Active |   |
| R-024 | SW-021 | Exe | Publisher | SW-021 SAS Universal Viewer - APP-DataMgmt | APP-DataMgmt | S-1-5-21-2718093461-1160385274-3394820157-1788 | O=SAS INSTITUTE INC. / SAS UNIVERSAL VIEWER | 1.5.0.0 and above | ca2b4538-d9eb-4cab-bef4-60abfc8dec6e | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-025 | SW-021 | Exe | Publisher | SW-021 SAS Universal Viewer - APP-MedWriting | APP-MedWriting | S-1-5-21-2718093461-1160385274-3394820157-1624 | O=SAS INSTITUTE INC. / SAS UNIVERSAL VIEWER | 1.5.0.0 and above | b1eab671-da85-4514-b52d-89280c09f08b | v1 | WO-2025-0407 |   |   | Active |   |
| R-026 | SW-022 | Exe | Publisher | SW-022 Pinnacle 21 Community - APP-DataMgmt | APP-DataMgmt | S-1-5-21-2718093461-1160385274-3394820157-1788 | O=PINNACLE 21, LLC / PINNACLE 21 COMMUNITY | 4.1.0.0 and above | cd30a18e-31b8-4c99-b733-5206f8b37c7c | v1 | WO-2025-0407 | v15 | WO-2026-0418 | Active |   |
| R-027 | SW-022 | Exe | Publisher | SW-022 Pinnacle 21 Community - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | O=PINNACLE 21, LLC / PINNACLE 21 COMMUNITY | 4.1.0.0 and above | f621c48d-3905-4c7d-846e-e5dd2993fa15 | v1 | WO-2025-0407 |   |   | Active |   |
| R-028 | SW-028 | Exe | Publisher | SW-028 1Password - All staff | All staff (Everyone) | S-1-1-0 | O=AGILEBITS INC. / 1PASSWORD | 8.10.0.0 and above | fd0057c1-d836-4807-93d4-6700b8c6b7e2 | v1 | WO-2025-0407 |   |   | Active |   |
| R-029 | BL-04 | Msi | Path | BL-04 Administrators - all installers | BUILTIN\\Administrators | S-1-5-32-544 | \*.\* | Any | 64ad46ff-0d71-4fa0-a30b-3f3d30c5433d | v1 | WO-2025-0407 |   |   | Active |   |
| R-030 | BL-05 | Msi | Path | BL-05 Windows Installer cache | All staff (Everyone) | S-1-1-0 | %WINDIR%\\INSTALLER\\\* | Any | 5b290184-345a-4453-b184-45305f6d9a54 | v1 | WO-2025-0407 |   |   | Active |   |
| R-031 | BL-06 | Script | Path | BL-06 Administrators - all scripts | BUILTIN\\Administrators | S-1-5-32-544 | \* | Any | ed97d0cb-15ff-430f-b82c-8d7832957725 | v1 | WO-2025-0407 |   |   | Active |   |
| R-032 | BL-07 | Script | Path | BL-07 Windows folder scripts | All staff (Everyone) | S-1-1-0 | %WINDIR%\\\* | Any | 9428c672-5fc3-47f4-808a-a0011f36dd2c | v1 | WO-2025-0407 | v2 | WO-2025-0431 | Active |   |
| R-033 | BL-08 | Script | Path | BL-08 Logon scripts | All staff (Everyone) | S-1-1-0 | \\\\ISLAIS.LOCAL\\NETLOGON\\\* | Any | bbe23694-76cb-41ee-b6ae-e8907f382fbc | v1 | WO-2025-0407 |   |   | Active |   |
| R-034 | BL-10 | Appx | Publisher | BL-10 Windows packaged apps | All staff (Everyone) | S-1-1-0 | CN=MICROSOFT WINDOWS, O=MICROSOFT CORPORATION / \* | 0.0.0.0 and above | cf9a0a44-b549-4f53-9dc4-3591094df77d | v1 | WO-2025-0407 |   |   | Active |   |
| R-035 | BL-11 | Appx | Publisher | BL-11 Microsoft packaged apps | All staff (Everyone) | S-1-1-0 | CN=MICROSOFT CORPORATION, O=MICROSOFT CORPORATION / \* | 0.0.0.0 and above | 6e74cbe6-f4f5-4041-8cbd-69a75180410c | v1 | WO-2025-0407 |   |   | Active |   |
| R-036 | SW-017 | Exe | Hash | SW-017 RStudio pandoc 3.8.1 (hash) - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | 1 file hash: PANDOC.EXE | Exact files | f97bcfc0-1067-4a28-8f26-c00c8be7b40e | v2 | WO-2025-0431 | v15 | WO-2026-0418 | Active |   |
| R-037 | SW-017 | Exe | Hash | SW-017 RStudio pandoc 3.8.1 (hash) - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | 1 file hash: PANDOC.EXE | Exact files | 359982c7-6442-4f43-b3e5-562dfcad742b | v2 | WO-2025-0431 | v15 | WO-2026-0418 | Active |   |
| R-038 | SW-023 | Exe | Publisher | SW-023 IB Edit Check Runner - APP-DataMgmt | APP-DataMgmt | S-1-5-21-2718093461-1160385274-3394820157-1788 | O=ISLAIS BIOMETRICS, INC. / IB EDIT CHECK RUNNER | 2.3.0.0 and above | 18d62dee-617e-4346-9c0f-07096e8eef0a | v2 | WO-2025-0431 | v15 | WO-2026-0418 | Active |   |
| R-039 | SW-025 | Exe | Publisher | SW-025 FileZilla - APP-DataMgmt | APP-DataMgmt | S-1-5-21-2718093461-1160385274-3394820157-1623 | O=TIM KOSSE / FILEZILLA | 3.67.0.0 and above | b9321bb4-ff3a-497b-babc-8d059b6d6650 | v2 | WO-2025-0431 |   |   | Removed | v15 |
| R-040 | SW-025 | Exe | Publisher | SW-025 FileZilla - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | O=TIM KOSSE / FILEZILLA | 3.67.0.0 and above | dd4447e3-6f40-4919-b3fb-af2507c334b8 | v2 | WO-2025-0431 |   |   | Removed | v15 |
| R-041 | SW-029 | Exe | Publisher | SW-029 Wireshark - APP-IT | APP-IT | S-1-5-21-2718093461-1160385274-3394820157-1625 | O=WIRESHARK FOUNDATION / WIRESHARK | 4.4.0.0 and above | 06f9e557-41ca-4e9d-a3be-263a48d379e4 | v2 | WO-2025-0431 |   |   | Active |   |
| R-042 | SW-030 | Exe | Publisher | SW-030 PuTTY - APP-IT | APP-IT | S-1-5-21-2718093461-1160385274-3394820157-1625 | O=SIMON TATHAM / PUTTY SUITE | 0.81.0.0 and above | 02969954-ae81-40c1-a91d-fe27a0e4bbda | v2 | WO-2025-0431 |   |   | Active |   |
| R-043 | BL-09 | Script | Path | BL-09 Group Policy scripts | All staff (Everyone) | S-1-1-0 | \\\\ISLAIS.LOCAL\\SYSVOL\\\* | Any | 0c5961ef-52be-465f-ad23-13d12223c7f7 | v2 | WO-2025-0431 |   |   | Active |   |
| R-044 | SW-014 | Script | Path | SW-014 SAS batch launchers - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | \\\\IB-FS01\\SASCFG\\LAUNCH\\\* | Any | f44537f8-baf0-4140-ace0-e866343d4d38 | v2 | WO-2025-0431 |   |   | Active |   |
| R-045 | SW-014 | Script | Path | SW-014 SAS batch launchers - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | \\\\IB-FS01\\SASCFG\\LAUNCH\\\* | Any | fe74967a-53c4-44e7-95cb-6110f5a64f23 | v2 | WO-2025-0431 |   |   | Active |   |
| R-046 | SW-023 | Script | Path | SW-023 Edit check jobs - APP-DataMgmt | APP-DataMgmt | S-1-5-21-2718093461-1160385274-3394820157-1788 | \\\\IB-FS01\\DMTOOLS\\\* | Any | eaef1c6b-7519-489f-a738-fb40bb471160 | v2 | WO-2025-0431 | v15 | WO-2026-0418 | Active |   |
| R-047 | SW-013 | Exe | Publisher | SW-013 Notepad++ - All staff | All staff (Everyone) | S-1-1-0 | O=NOTEPAD++ / NOTEPAD++ | 8.8.0.0 and above | 3b2df2b4-24ab-4e5f-baad-09a680c889f5 | v4 | WO-2026-0046 |   |   | Active |   |
| R-048 | EXC-2026-01 | Exe | Publisher | EXC-2026-01 Beyond Compare 5 - Jin Martinez - exp 2026-04-28 | Jin Martinez | S-1-5-21-2718093461-1160385274-3394820157-1152 | O=SCOOTER SOFTWARE, INC. / BEYOND COMPARE | 5.0.0.0 and above | e0398af4-5bbe-4399-9451-503bdc32d8c2 | v4 | WO-2026-0046 |   |   | Removed | v8 |
| R-049 | EXC-2026-02 | Exe | Publisher | EXC-2026-02 EndNote 21 - Sean Nelson - exp 2026-02-24 | Sean Nelson | S-1-5-21-2718093461-1160385274-3394820157-1147 | O=CLARIVATE ANALYTICS (US) LLC / ENDNOTE | 21.0.0.0 and above | ddcb4645-f24c-46e7-ad6f-1ddc06c4e082 | v4 | WO-2026-0046 |   |   | Removed | v5 |
| R-050 | SW-024 | Exe | Publisher | SW-024 EndNote - APP-MedWriting | APP-MedWriting | S-1-5-21-2718093461-1160385274-3394820157-1624 | O=CLARIVATE ANALYTICS (US) LLC / ENDNOTE | 21.0.0.0 and above | 1eb17979-a8d4-40f8-a207-479d5f33e0e9 | v5 | WO-2026-0079 |   |   | Active |   |
| R-051 | EXC-2026-03 | Exe | Publisher | EXC-2026-03 Tableau Desktop - Maria Carter - exp 2026-05-19 | Maria Carter | S-1-5-21-2718093461-1160385274-3394820157-1115 | O=TABLEAU SOFTWARE, LLC / TABLEAU DESKTOP | 24.2.0.0 and above | 1328747d-a142-4ddf-b06f-8f2970060e21 | v5 | WO-2026-0079 |   |   | Removed | v9 |
| R-052 | EXC-2026-04 | Exe | Hash | EXC-2026-04 G\*Power 3.1.9.7 - Maria Carter - exp 2026-06-09 | Maria Carter | S-1-5-21-2718093461-1160385274-3394820157-1115 | 1 file hash: GPOWER.EXE | Exact files | d5a0554c-035f-47e4-a252-9522ad3a213d | v6 | WO-2026-0108 |   |   | Removed | v10 |
| R-053 | EXC-2026-05 | Exe | Publisher | EXC-2026-05 JetBrains PyCharm - Jin Martinez - exp 2026-07-02 | Jin Martinez | S-1-5-21-2718093461-1160385274-3394820157-1152 | O=JETBRAINS S.R.O. / PYCHARM | 253.0.0.0 and above | 897b0e98-bcf1-4a6c-85a9-1732041a5c76 | v7 | WO-2026-0139 |   |   | Removed | v11 |
| R-054 | SW-027 | Exe | Publisher | SW-027 Beyond Compare - APP-StatProg | APP-StatProg | S-1-5-21-2718093461-1160385274-3394820157-1622 | O=SCOOTER SOFTWARE, INC. / BEYOND COMPARE | 5.0.0.0 and above | feca7f21-c644-41e2-ad11-2bf81be94af0 | v8 | WO-2026-0171 |   |   | Active |   |
| R-055 | EXC-2026-06 | Exe | Publisher | EXC-2026-06 Cisco Webex - Frances Matthews - exp 2026-05-19 | Frances Matthews | S-1-5-21-2718093461-1160385274-3394820157-1112 | O=CISCO SYSTEMS, INC. / CISCO WEBEX MEETINGS | 45.0.0.0 and above | eaa140e3-c1de-4828-a078-48e8e772eb4c | v8 | WO-2026-0171 |   |   | Removed | v9 |
| R-056 | SW-020 | Exe | Publisher | SW-020 Tableau Desktop - APP-Biostat | APP-Biostat | S-1-5-21-2718093461-1160385274-3394820157-1621 | O=TABLEAU SOFTWARE, LLC / TABLEAU DESKTOP | 24.2.0.0 and above | 35aa9591-4ce6-458f-82ea-4cd425926da1 | v9 | WO-2026-0198 |   |   | Active |   |
| R-057 | EXC-2026-07 | Exe | Publisher | EXC-2026-07 Tableau Desktop - Michael Moreno - exp 2026-07-14 | Michael Moreno | S-1-5-21-2718093461-1160385274-3394820157-1140 | O=TABLEAU SOFTWARE, LLC / TABLEAU DESKTOP | 24.2.0.0 and above | 27ecbfe2-1614-43e4-8f4c-e685f31ff1b4 | v9 | WO-2026-0198 |   |   | Removed | v12 |
| R-058 | EXC-2026-08 | Exe | Publisher | EXC-2026-08 Snagit 2026 - Sean Nelson - exp 2026-09-30 | Sean Nelson | S-1-5-21-2718093461-1160385274-3394820157-1147 | O=TECHSMITH CORPORATION / SNAGIT | 26.0.0.0 and above | 80d6ea8c-a05a-4059-aca9-6899bde1f263 | v11 | WO-2026-0262 |   |   | Removed | v15 |
| R-059 | EXC-2026-09 | Exe | Publisher | EXC-2026-09 Python 3.12 - Mason Sanders - exp 2026-10-09 | Mason Sanders | S-1-5-21-2718093461-1160385274-3394820157-1739 | O=PYTHON SOFTWARE FOUNDATION / PYTHON | 3.12.10150.1013 and above | 7839fc47-837f-40d9-a9f1-3864f661a5f6 | v12 | WO-2026-0277 |   |   | Removed | v15 |

… (12 more rows in the original file)

**Sheet: Exceptions**

| Exception | User | Software | Reason | Approved by | Start | Expiry | Status | Closed | Closing note |
|---|---|---|---|---|---|---|---|---|---|
| EXC-2026-01 | Jin Martinez | Beyond Compare 5 | Double-programming QC | Frances Matthews | 2026-02-03 | 2026-04-28 | Closed | 2026-04-28 | Approved for APP-StatProg as SW-027 |
| EXC-2026-02 | Sean Nelson | EndNote 21 | Trial ahead of purchase | Frances Matthews | 2026-02-03 | 2026-02-24 | Closed | 2026-02-24 | Approved as SW-024 |
| EXC-2026-03 | Maria Carter | Tableau Desktop | Trial for DSMB graphics | Frances Matthews | 2026-02-24 | 2026-05-19 | Closed | 2026-05-19 | Approved as SW-020 |
| EXC-2026-04 | Maria Carter | G\*Power 3.1.9.7 | Sample size checks, IB-2309 | Frances Matthews | 2026-03-17 | 2026-06-09 | Closed | 2026-06-09 | Expired |
| EXC-2026-05 | Jin Martinez | JetBrains PyCharm | Define-XML tooling | Frances Matthews | 2026-04-07 | 2026-07-02 | Closed | 2026-07-02 | Expired |
| EXC-2026-06 | Frances Matthews | Cisco Webex | Sponsor audit hosted on Webex | Frances Matthews | 2026-04-28 | 2026-05-19 | Closed | 2026-05-19 | Expired |
| EXC-2026-07 | Michael Moreno | Tableau Desktop | Enrollment dashboard, IB-2311 | Frances Matthews | 2026-05-19 | 2026-07-14 | Closed | 2026-07-14 | Expired. Dashboard passed to Biostatistics. |
| EXC-2026-08 | Sean Nelson | Snagit 2026 | CSR figure captures, IB-2309 | Frances Matthews | 2026-07-02 | 2026-09-30 | Closed | 2026-10-20 | Not renewed. Expired 30 Sep 2026; rule removed in v15. |
| EXC-2026-09 | Mason Sanders | Python 3.12 | Dataset comparison, IB-2311 | Frances Matthews | 2026-07-14 | 2026-10-09 | Closed | 2026-10-20 | Contract ended 30 Sep 2026; rule removed in v15. |
| EXC-2026-10 | Mason Sanders | QC batch files on study share | Overnight QC runs, IB-2311 | Frances Matthews | 2026-07-14 | 2026-10-09 | Closed | 2026-10-20 | Contract ended 30 Sep 2026; rule removed in v15. |
| EXC-2026-11 | Maria Carter | G\*Power 3.1.9.7 | Re-check of legacy sample sizes | Frances Matthews | 2026-07-21 | 2026-12-31 | Open |   |   |
| EXC-2026-12 | Jin Martinez | JetBrains PyCharm | Define-XML tooling, second round | Frances Matthews | 2026-09-01 | 2026-11-27 | Closed | 2026-10-20 | Moved to Data Management 5 Oct; rule removed in v15. |
| EXC-2026-13 | Kelly Lynch | Python 3.13 | ADaM comparison checks, IB-2417 | Frances Matthews | 2026-10-20 | 2027-01-15 | Open |   |   |

**Sheet: Block review**

| Month | File | Publisher / product | User(s) | Events | Decision | Reason | Rule / version |
|---|---|---|---|---|---|---|---|
| 2026-08 | SPOTIFYSETUP.EXE | Spotify AB / Spotify | Sean Nelson | 2 | Leave blocked | Not approved | — |
| 2026-08 | ANYDESK.EXE | AnyDesk Software GmbH / AnyDesk | Michael Moreno | 1 | Leave blocked | Not approved. Vendor support call moved to Zoom. | — |
| 2026-08 | WIRESHARK.EXE | Wireshark Foundation / Wireshark | Jin Martinez | 1 | Leave blocked | Approved for APP-IT only | — |
| 2026-08 | SETUP\_ODBC.BAT | Unsigned | Maria Carter | 3 | Leave blocked | Run from Downloads. IT installed the driver instead. | — |
| 2026-08 | PYCHARM64.EXE | JetBrains s.r.o. / PyCharm | Jin Martinez | 2 | Allow | New exception approved | EXC-2026-12, v14 |
| 2026-09 | GRAMMARLYINSTALLER.EXE | Grammarly, Inc. / Grammarly for Windows | Sean Nelson | 1 | Leave blocked | Not approved. Sends text off site. | — |
| 2026-09 | DROPBOXINSTALLER.EXE | Dropbox, Inc / Dropbox | Frances Matthews | 1 | Leave blocked | Not approved. Sponsor files to come through Box. | — |
| 2026-09 | TABLEAU.EXE | Tableau Software, LLC / Tableau Desktop | Michael Moreno | 4 | Leave blocked | Approved for APP-Biostat only | — |
| 2026-10 | DRAW.IO-28.2.5.MSI | JGraph Ltd / draw.io | Kelly Lynch | 2 | Leave blocked | Not approved. Installer run from Downloads; IT does all installs. | — |
| 2026-10 | SPOTIFY.EXE | Spotify AB / Spotify | Sean Nelson | 4 | Leave blocked | Not approved | — |
| 2026-10 | TABLEAU.EXE | Tableau Software, LLC / Tableau Desktop | Michael Moreno | 2 | Leave blocked | Approved for APP-Biostat only. EXC-2026-07 expired 14 Jul. | — |
| 2026-10 | ACROBAT.EXE | Adobe Inc. / Adobe Acrobat | Evelyn Wheeler, Frances Matthews, Kelly Lynch, Maria Carter, Michael Moreno, Sean Nelson | 20 | Allow | Approved for all staff. Acrobat updated itself to 26.1.20214.0 and the rule stopped at 25.1.20999. Upper limit removed. | SW-004, v15 |
| 2026-10 | ATMGR.EXE | Cisco Systems, Inc. / Cisco Webex Meetings | Frances Matthews | 2 | Leave blocked | Not approved. EXC-2026-06 expired 19 May. | — |
| 2026-10 | SAS.EXE | SAS Institute Inc. / SAS 9.4 for Windows | Jin Martinez | 2 | Leave blocked | Approved for APP-Biostat and APP-StatProg only. Moved to Data Management 5 Oct. | — |
| 2026-10 | GRAMMARLYINSTALLER.EXE | Grammarly, Inc. / Grammarly for Windows | Sean Nelson | 1 | Leave blocked | Not approved. Same decision as September. | — |
| 2026-10 | TEAMVIEWERQS\_X64.EXE | TeamViewer Germany GmbH / TeamViewer QuickSupport | Michael Moreno | 2 | Leave blocked | Not approved | — |
| 2026-10 | FILEZILLA.EXE | Tim Kosse / FileZilla | Michael Moreno | 2 | Leave blocked | Retired 12 Oct. Replaced by WinSCP (SW-026). | — |
| 2026-10 | SASUV.EXE | SAS Institute Inc. / SAS Universal Viewer | Jin Martinez, Michael Moreno | 8 | Allow | APP-DataMgmt rebuilt 8 Oct; rule still had the old group SID. Now has the new one. | SW-021, v15 |
| 2026-10 | PINNACLE 21 COMMUNITY.EXE | Pinnacle 21, LLC / Pinnacle 21 Community | Jin Martinez, Michael Moreno | 10 | Allow | APP-DataMgmt rebuilt 8 Oct; rule still had the old group SID. Now has the new one. | SW-022, v15 |
| 2026-10 | IBEDITCHECK.EXE | Islais Biometrics, Inc. / IB Edit Check Runner | Jin Martinez, Michael Moreno | 6 | Allow | APP-DataMgmt rebuilt 8 Oct; rule still had the old group SID. Now has the new one. | SW-023, v15 |
| 2026-10 | CONVERT-XPT.PS1 | Unsigned | Jin Martinez | 1 | Leave blocked | Not approved. Script run from Downloads. | — |
| 2026-10 | RUN\_EDITCHECKS.PS1 | Unsigned | Jin Martinez, Michael Moreno | 4 | Allow | Edit check job in \\\\IB-FS01\\DMTOOLS. APP-DataMgmt rebuilt 8 Oct; rule still had the old group SID. Now has the new one. | SW-023, v15 |
| 2026-10 | LAB\_RANGE\_LOAD.PS1 | Unsigned | Michael Moreno | 2 | Allow | Edit check job in \\\\IB-FS01\\DMTOOLS. APP-DataMgmt rebuilt 8 Oct; rule still had the old group SID. Now has the new one. | SW-023, v15 |
| 2026-10 | PYTHON.EXE | Python Software Foundation / Python | Kelly Lynch | 2 | Allow | New exception approved, from 20 Oct | EXC-2026-13, v15 |
| 2026-10 | RSTUDIO.EXE | Posit Software, PBC / RStudio | Kelly Lynch, Maria Carter | 5 | Allow | Approved new release on the pilot laptops. Publisher is now Posit, not RStudio; rule updated. | SW-017, v15 |
| 2026-10 | RGUI.EXE | Unsigned | Kelly Lynch, Maria Carter | 4 | Allow | Approved new release (R 4.5.3) on the pilot laptops. Hashes replaced. | SW-016, v15 |
| 2026-10 | RSCRIPT.EXE | Unsigned | Kelly Lynch, Maria Carter | 4 | Allow | Approved new release (R 4.5.3) on the pilot laptops. Hashes replaced. | SW-016, v15 |
| 2026-10 | PASS.EXE | NCSS, LLC / PASS 2026 | Maria Carter | 3 | Allow | Approved 9 Oct for APP-Biostat, no rule yet. Rule added. | SW-031, v15 |
| 2026-10 | JAGS.BAT | Unsigned | Maria Carter | 2 | Allow | Approved 9 Oct for APP-Biostat and APP-StatProg, no rule yet. Script rule added. | SW-032, v15 |

**Sheet: Change log**

| Policy version | Date live | Work order | Prepared by | Rules added | Rules changed | Rules removed | Rules in policy | Summary |
|---|---|---|---|---|---|---|---|---|
| v1 | 2025-11-18 | WO-2025-0407 | Evelyn Wheeler | 35 | 0 | 0 | 35 | First policy, audit only. Baseline rules and software in use at rollout. |
| v2 | 2025-12-09 | WO-2025-0431 | Evelyn Wheeler | 11 | 2 | 0 | 46 | Gaps found in audit: RStudio pandoc, edit checks, FileZilla, Wireshark, PuTTY, SYSVOL scripts, SAS launchers. Writable folders excepted from the Windows rules. |
| v3 | 2026-01-13 | WO-2026-0011 | Evelyn Wheeler | 0 | 0 | 0 | 46 | Enforcement switched on for Appx, Exe, Msi and Script. No rule changes. |
| v4 | 2026-02-03 | WO-2026-0046 | Evelyn Wheeler | 3 | 0 | 0 | 49 | Notepad++ added. EXC-2026-01 and -02 added. |
| v5 | 2026-02-24 | WO-2026-0079 | Evelyn Wheeler | 2 | 0 | 1 | 50 | EndNote approved for Medical Writing, EXC-2026-02 closed. EXC-2026-03 added. |
| v6 | 2026-03-17 | WO-2026-0108 | Evelyn Wheeler | 1 | 0 | 0 | 51 | EXC-2026-04 added. |
| v7 | 2026-04-07 | WO-2026-0139 | Evelyn Wheeler | 1 | 0 | 0 | 52 | EXC-2026-05 added. |
| v8 | 2026-04-28 | WO-2026-0171 | Evelyn Wheeler | 2 | 0 | 1 | 53 | Beyond Compare approved for Statistical Programming, EXC-2026-01 closed. EXC-2026-06 added. |
| v9 | 2026-05-19 | WO-2026-0198 | Randy Kealoha | 2 | 0 | 2 | 53 | Tableau approved for Biostatistics, EXC-2026-03 closed. EXC-2026-06 closed. EXC-2026-07 added. |
| v10 | 2026-06-09 | WO-2026-0229 | Randy Kealoha | 0 | 0 | 1 | 52 | EXC-2026-04 closed. |
| v11 | 2026-07-02 | WO-2026-0262 | Randy Kealoha | 1 | 1 | 1 | 52 | Acrobat minimum raised to 25.1.20577.0. EXC-2026-05 closed. EXC-2026-08 added. |
| v12 | 2026-07-14 | WO-2026-0277 | Randy Kealoha | 2 | 0 | 1 | 53 | EXC-2026-07 closed. EXC-2026-09 and -10 added. |
| v13 | 2026-07-21 | WO-2026-0286 | Randy Kealoha | 2 | 0 | 0 | 55 | WinSCP temporary path rule. EXC-2026-11 added. |
| v14 | 2026-09-01 | WO-2026-0349 | Randy Kealoha | 1 | 0 | 0 | 56 | EXC-2026-12 added. |
| v15 | 2026-10-20 | WO-2026-0418 |   | 8 | 12 | 7 | 57 | PASS and JAGS rules added. WinSCP temporary path rule replaced by publisher rules. R moved to 4.5.3 and RStudio to 2026.9.0.387. FileZilla retired. APP-DataMgmt rules given the new group SID. Acrobat upper version limit removed. EXC-2026-13 added. EXC-2026-11 renewed from 16 Oct to 31 Dec 2026. … |

## SEC-AppLocker-Workstations\_v15.xml

[Open the file](output/SEC-AppLocker-Workstations_v15.xml) · XML, 32 KB

```
<AppLockerPolicy Version="1">
  <RuleCollection Type="Appx" EnforcementMode="Enabled">
    <FilePublisherRule Id="cf9a0a44-b549-4f53-9dc4-3591094df77d" Name="BL-10 Windows packaged apps" Description="WO-2025-0407, 2025-11-18." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=MICROSOFT WINDOWS, O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="6e74cbe6-f4f5-4041-8cbd-69a75180410c" Name="BL-11 Microsoft packaged apps" Description="WO-2025-0407, 2025-11-18." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=MICROSOFT CORPORATION, O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
  </RuleCollection>
  <RuleCollection Type="Dll" EnforcementMode="NotConfigured" />
  <RuleCollection Type="Exe" EnforcementMode="Enabled">
    <FilePathRule Id="fd686d83-a829-4351-8ff4-27c7de5755d2" Name="BL-01 Administrators - all files" Description="WO-2025-0407, 2025-11-18." UserOrGroupSid="S-1-5-32-544" Action="Allow">
      <Conditions>
        <FilePathCondition Path="*" />
      </Conditions>
    </FilePathRule>
    <FilePathRule Id="a61c8b2c-a319-4cd0-9690-d2177cad7b51" Name="BL-02 Windows folder" Description="WO-2025-0431, 2025-12-09." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%WINDIR%\*" />
      </Conditions>
      <Exceptions>
        <FilePathCondition Path="%SYSTEM32%\COM\DMP\*" />
        <FilePathCondition Path="%SYSTEM32%\FXSTMP\*" />
        <FilePathCondition Path="%SYSTEM32%\SPOOL\DRIVERS\COLOR\*" />
        <FilePathCondition Path="%SYSTEM32%\TASKS\*" />
        <FilePathCondition Path="%WINDIR%\REGISTRATION\CRMLOG\*" />
        <FilePathCondition Path="%WINDIR%\TASKS\*" />
        <FilePathCondition Path="%WINDIR%\TEMP\*" />
        <FilePathCondition Path="%WINDIR%\TRACING\*" />
      </Exceptions>
    </FilePathRule>
    <FilePublisherRule Id="3e20f9c7-a715-4696-92f2-59c6e2e07d39" Name="BL-03 Microsoft signed" Description="WO-2025-0407, 2025-11-18." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="0f331e19-b8b7-4149-817e-f8be1fe0ae34" Name="SW-002 Google Chrome - All staff" Description="WO-2025-0407, 2025-11-18. Min version 140.0.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=GOOGLE LLC, L=MOUNTAIN VIEW, S=CALIFORNIA, C=US" ProductName="GOOGLE CHROME" BinaryName="*">
          <BinaryVersionRange LowSection="140.0.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="a53c0e36-fe1c-4aa0-addb-597cb5447ae3" Name="SW-003 Firefox - All staff" Description="WO-2025-0407, 2025-11-18. Min version 140.0.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=MOZILLA CORPORATION, L=SAN FRANCISCO, S=CALIFORNIA, C=US" ProductName="FIREFOX" BinaryName="*">
          <BinaryVersionRange LowSection="140.0.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="a353d177-45b1-4bd3-8fc0-08ea6457ae01" Name="SW-004 Adobe Acrobat - All staff" Description="WO-2026-0418, 2026-10-20. Min version 25.1.20577.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=ADOBE INC., L=SAN JOSE, S=CA, C=US" ProductName="ADOBE ACROBAT" BinaryName="*">
          <BinaryVersionRange LowSection="25.1.20577.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="26f27108-5cdf-46df-b2cd-dc502af7579d" Name="SW-005 Zoom Workplace - All staff" Description="WO-2025-0407, 2025-11-18. Min version 6.2.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=ZOOM COMMUNICATIONS, INC., L=SAN JOSE, S=CALIFORNIA, C=US" ProductName="ZOOM WORKPLACE" BinaryName="*">
          <BinaryVersionRange LowSection="6.2.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="0c359ffe-02c2-4522-9236-272708e784ff" Name="SW-006 Slack - All staff" Description="WO-2025-0407, 2025-11-18. Min version 4.40.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=SLACK TECHNOLOGIES, LLC, L=SAN FRANCISCO, S=CALIFORNIA, C=US" ProductName="SLACK" BinaryName="*">
          <BinaryVersionRange LowSection="4.40.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="f176ff21-df52-40a2-a0bb-a0ed0733cea8" Name="SW-007 Box Drive - All staff" Description="WO-2025-0407, 2025-11-18. Min version 2.42.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=BOX, INC., L=REDWOOD CITY, S=CALIFORNIA, C=US" ProductName="BOX" BinaryName="*">
          <BinaryVersionRange LowSection="2.42.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FileHashRule Id="7998825f-0a50-4121-b015-27646d4cdb40" Name="SW-008 7-Zip 25.01 (hash) - All staff" Description="WO-2025-0407, 2025-11-18." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FileHashCondition>
          <FileHash Type="SHA256" Data="0x199E70AD45E28C1C25C7673FDA5989AA00B1D0406334801A5A6E4F38F6F8DAF2" SourceFileName="7Z.EXE" SourceFileLength="802011" />
          <FileHash Type="SHA256" Data="0x359FAC04010BD253408537BE26B85DF569DDBB5FD8DF9CA7281C91012980C37D" SourceFileName="7ZFM.EXE" SourceFileLength="959979" />
          <FileHash Type="SHA256" Data="0xAB900F5CF5311DFEA30F3DBD15A5838E2085E30E2ADFF2B15A447E4C479FFBB8" SourceFileName="7ZG.EXE" SourceFileLength="617862" />
        </FileHashCondition>
      </Conditions>
    </FileHashRule>
    <FilePublisherRule Id="ff789b6f-8dd2-4151-9535-498cee63c4c3" Name="SW-009 Cisco Secure Client - All staff" Description="WO-2025-0407, 2025-11-18. Min version 5.1.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=CISCO SYSTEMS, INC., L=SAN JOSE, S=CALIFORNIA, C=US" ProductName="CISCO SECURE CLIENT" BinaryName="*">
          <BinaryVersionRange LowSection="5.1.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="7895540c-1bf8-47b8-8c04-02e0cd36d85b" Name="SW-010 CrowdStrike Falcon Sensor - All staff" Description="WO-2025-0407, 2025-11-18. Min version 7.10.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=CROWDSTRIKE, INC., L=SUNNYVALE, S=CALIFORNIA, C=US" ProductName="CROWDSTRIKE FALCON SENSOR" BinaryName="*">
          <BinaryVersionRange LowSection="7.10.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="519f319d-ceea-4dfe-a5c4-49037f98b5f3" Name="SW-011 Okta Verify - All staff" Description="WO-2025-0407, 2025-11-18. Min version 5.0.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=OKTA, INC., L=SAN FRANCISCO, S=CALIFORNIA, C=US" ProductName="OKTA VERIFY" BinaryName="*">
          <BinaryVersionRange LowSection="5.0.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="3240c7f2-3ce1-48b8-aa7a-2abab19361b7" Name="SW-012 Dell Command Update - All staff" Description="WO-2025-0407, 2025-11-18. Min version 5.4.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=DELL INC, L=ROUND ROCK, S=TEXAS, C=US" ProductName="DELL COMMAND | UPDATE" BinaryName="*">
          <BinaryVersionRange LowSection="5.4.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="3b2df2b4-24ab-4e5f-baad-09a680c889f5" Name="SW-013 Notepad++ - All staff" Description="WO-2026-0046, 2026-02-03. Min version 8.8.0.0." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=NOTEPAD++, L=SAINT CLOUD, S=ILE-DE-FRANCE, C=FR" ProductName="NOTEPAD++" BinaryName="*">
          <BinaryVersionRange LowSection="8.8.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="bb07c491-346d-4612-9f10-ad323ea0f7f5" Name="SW-014 SAS 9.4 - APP-Biostat" Description="WO-2025-0407, 2025-11-18. Min version 9.4.0.0." UserOrGroupSid="S-1-5-21-2718093461-1160385274-3394820157-1621" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=SAS INSTITUTE INC., L=CARY, S=NORTH CAROLINA, C=US" ProductName="SAS 9.4 FOR WINDOWS" BinaryName="*">
          <BinaryVersionRange LowSection="9.4.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="7c4fc81c-333f-4527-a2f9-6497c0c2c25a" Name="SW-014 SAS 9.4 - APP-StatProg" Description="WO-2025-0407, 2025-11-18. Min version 9.4.0.0." UserOrGroupSid="S-1-5-21-2718093461-1160385274-3394820157-1622" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=SAS INSTITUTE INC., L=CARY, S=NORTH CAROLINA, C=US" ProductName="SAS 9.4 FOR WINDOWS" BinaryName="*">
          <BinaryVersionRange LowSection="9.4.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="9749df33-7b3c-4705-a9c2-c0ead18c3bff" Name="SW-015 JMP 18 - APP-Biostat" Description="WO-2025-0407, 2025-11-18. Min version 18.0.0.0." UserOrGroupSid="S-1-5-21-2718093461-1160385274-3394820157-1621" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=JMP STATISTICAL DISCOVERY LLC, L=CARY, S=NORTH CAROLINA, C=US" ProductName="JMP 18" BinaryName="*">
          <BinaryVersionRange LowSection="18.0.0.0" HighSection="*" />
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FileHashRule Id="768081bb-1a58-4b35-b82a-49794ef54fec" Name="SW-016 R 4.5.3 (hash) - APP-Biostat" Description="WO-2026-0418, 2026-10-20." UserOrGroupSid="S-1-5-21-2718093461-1160385274-3394820157-1621" Action="Allow">
      <Conditions>
        <FileHashCondition>
          <FileHash Type="SHA256" Data="0xD70E8EF19EE8C435C5D334335849C84D9F0AF4E5ED341AC03BE5E2AA251C53B6" SourceFileName="R.EXE" SourceFileLength="121194" />
          <FileHash Type="SHA256" Data="0x6E3F68D3316940E2030C2D371E408FE6390A21A8C57020DCE33E8E12E0D0E02C" SourceFileName="RSCRIPT.EXE" SourceFileLength="76068" />
          <FileHash Type="SHA256" Data="0x1875B2962ADDB27290AF708BE17B34856440357FE15EF7B3B0B8E286B0656F83" SourceFileName="OPEN.EXE" SourceFileLength="69696" />

… (the rest is in the original file)
```
