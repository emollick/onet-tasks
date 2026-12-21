# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_Emily\_to\_QA.eml

[Open the file](inputs/RE_Emily_to_QA.eml) · email, 2 KB

```
From: Carlos Vandenberg <cvandenberg@saladocreektechdata.com>
To: Maxine Hicks <mhicks@saladocreektechdata.com>
Cc: Emily Harris <eharris@saladocreektechdata.com>, Diana Nguyen <dnguyen@saladocreektechdata.com>, Lucas Rose <lrose@saladocreektechdata.com>
Date: Fri, 14 Aug 2026 09:26:41 -0500
Subject: RE: Emily to QA

Works for me. I have Austin's foldout plates since the 3rd, so Emily only
has her own three to finish. I still need PlateSplit for his.

She should draw those three in Halyard, not IsoPlate. The customer gets one
set of source files and I don't want to convert them in October.

Carlos

-----Original Message-----
From: Maxine Hicks
Sent: Thursday, August 13, 2026 4:02 PM
To: Emily Harris; Diana Nguyen; Carlos Vandenberg
Cc: Lucas Rose
Subject: Emily to QA

All,

Emily moves to QA on Monday, August 31. Diana will have her running
BREXCheck and valpack (from VS Code, same as Diana) from the first day.

She also finishes the foldouts for WP 0042, 0043 and 0044. That runs to
September 30. Until then she keeps the illustration programs while she is
in QA. I approve that as an exception under section 5 of the standard.
Diana checks those three work packages, not Emily. Emily checks nothing
she drew. Diana's own access does not change.

After September 30 she is QA only.

Maxine
```

## SCTD-AppControl-Workstations\_v1.7.xml

[Open the file](inputs/SCTD-AppControl-Workstations_v1.7.xml) · XML, 10 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<AppLockerPolicy Version="1">
  <RuleCollection Type="Appx" EnforcementMode="NotConfigured"/>
  <RuleCollection Type="Exe" EnforcementMode="AuditOnly">
    <FilePathRule Id="921cc481-6e17-4653-8f75-050b80acca20" Name="(Default Rule) All files located in the Program Files folder" Description="Allows members of the Everyone group to run applications that are located in the Program Files folder." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%PROGRAMFILES%\*"/>
      </Conditions>
    </FilePathRule>
    <FilePathRule Id="a61c8b2c-a319-4cd0-9690-d2177cad7b51" Name="(Default Rule) All files located in the Windows folder" Description="Allows members of the Everyone group to run applications that are located in the Windows folder." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%WINDIR%\*"/>
      </Conditions>
      <Exceptions>
        <FilePathCondition Path="%WINDIR%\Temp\*"/>
        <FilePathCondition Path="%WINDIR%\Tasks\*"/>
      </Exceptions>
    </FilePathRule>
    <FilePathRule Id="fd686d83-a829-4351-8ff4-27c7de5755d2" Name="(Default Rule) All files" Description="Allows members of the local Administrators group to run all applications." UserOrGroupSid="S-1-5-32-544" Action="Allow">
      <Conditions>
        <FilePathCondition Path="*"/>
      </Conditions>
    </FilePathRule>
    <FilePublisherRule Id="9e0e2366-e7d4-5db8-9416-fd89d2a24ee6" Name="Arklow backup" Description="Tray agent runs from ProgramData on every workstation. CHG-0046" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePathRule Id="eaa5b40c-fd6a-5a7d-ba21-cb3b380e51c8" Name="SCTD in-house programs" Description="cuistamp and friends. C:\SCTD\bin is read-only to staff. CHG-0047" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%OSDRIVE%\SCTD\bin\*"/>
      </Conditions>
    </FilePathRule>
    <FilePublisherRule Id="28e9d3ac-7b2d-5445-b146-0f374b8d21a3" Name="TransitLock client" Description="Customer file transfer. CHG-0049" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=TRANSITLOCK INC., L=DENVER, S=COLORADO, C=US" ProductName="TRANSITLOCK CLIENT" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="749bbdd9-f1d1-51a0-a896-0ef0b0dc7490" Name="Deny - TransitLock for contractors" Description="Contract staff do not send files to customers. CHG-0049" UserOrGroupSid="S-1-5-21-2718840955-1130422761-3904417286-1205" Action="Deny">
      <Conditions>
        <FilePublisherCondition PublisherName="O=TRANSITLOCK INC., L=DENVER, S=COLORADO, C=US" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="a1db7b02-afea-5df7-af56-64c90701b69c" Name="Perch Meetings 5.16.2 and later" Description="Per-user install. Older builds blocked, vendor notice PSA-2026-03. CHG-0061" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="O=PERCH SOFTWARE INC., L=AUSTIN, S=TEXAS, C=US" ProductName="PERCH MEETINGS" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="5.16.2.0"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="97208623-9df4-5bb0-8e24-32b18b5673e3" Name="Deny - Perch Assist" Description="Remote control add-in, refused. CHG-0062" UserOrGroupSid="S-1-1-0" Action="Deny">
      <Conditions>
        <FilePublisherCondition PublisherName="O=PERCH SOFTWARE INC., L=AUSTIN, S=TEXAS, C=US" ProductName="PERCH ASSIST" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="879bdbd6-2948-5ebe-a073-a53f9e6d6c31" Name="Deny - Brightline illustration programs for QA" Description="QA do not hold the tools used to change what they check. CHG-0053" UserOrGroupSid="S-1-5-21-2718840955-1130422761-3904417286-1203" Action="Deny">
      <Conditions>
        <FilePublisherCondition PublisherName="O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePathRule Id="d8dd90cf-255d-55a7-9b8b-15a4398ab1e8" Name="IT tools" Description="Sysinternals set in C:\Tools. CHG-0055" UserOrGroupSid="S-1-5-21-2718840955-1130422761-3904417286-1204" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%SYSTEMDRIVE%\Tools\*"/>
      </Conditions>
    </FilePathRule>
    <FileHashRule Id="9689801e-47d9-567b-bf46-312b11cde44d" Name="BREXCheck 5.2.0" Description="Unsigned. CHG-0057" UserOrGroupSid="S-1-5-21-2718840955-1130422761-3904417286-1203" Action="Allow">
      <Conditions>
        <FileHashCondition>
          <FileHash Type="SHA256" Data="0xEF03AABDBA88CF79BA524679C30240AF34D2E0E66E801A64CC9F9AEF0EBEDC01" SourceFileName="brexcheck.exe" SourceFileLength="2790400"/>
          <FileHash Type="SHA256" Data="0xD214F2CEABFCA056D93E27086604EBD8CD18182DC2CAF61512907901D2D066BF" SourceFileName="brexgui.exe" SourceFileLength="4102656"/>
        </FileHashCondition>
      </Conditions>
    </FileHashRule>
    <FileHashRule Id="4055736e-70d2-576e-97b2-0bbcdece7007" Name="PlateSplit 1.3" Description="Unsigned foldout splitter. CHG-0066" UserOrGroupSid="S-1-5-21-2718840955-1130422761-3904417286-1119" Action="Allow">
      <Conditions>
        <FileHashCondition>
          <FileHash Type="SHA256" Data="0x9DCAF11827CA50B0ADBD8C0622BE2329831E948653D25F40814CA40B9C0E7AD1" SourceFileName="platesplit.exe" SourceFileLength="418304"/>
        </FileHashCondition>
      </Conditions>
    </FileHashRule>
    <FileHashRule Id="a31383f8-b06c-5542-943f-295b4637d6d0" Name="cgmfix 0.9" Description="One-off CGM header repair, WP 0031 batch. CHG-0052" UserOrGroupSid="S-1-5-21-2718840955-1130422761-3904417286-1111" Action="Allow">
      <Conditions>
        <FileHashCondition>
          <FileHash Type="SHA256" Data="0x51E62BD994CFA4BB368F5D9970626299E162D0FD50DCE85D527C2C7A7B82A47A" SourceFileName="cgmfix.exe" SourceFileLength="233472"/>
        </FileHashCondition>
      </Conditions>
    </FileHashRule>
  </RuleCollection>
  <RuleCollection Type="Msi" EnforcementMode="Enabled">
    <FilePublisherRule Id="b7af7102-efde-4369-8a89-7a6a392d1473" Name="(Default Rule) All digitally signed Windows Installer files" Description="Allows members of the Everyone group to run digitally signed Windows Installer files." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="*" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePathRule Id="5b290184-345a-4453-b184-45305f6d9a54" Name="(Default Rule) All Windows Installer files in %systemdrive%\Windows\Installer" Description="Allows members of the Everyone group to run all Windows Installer files located in %systemdrive%\Windows\Installer." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%WINDIR%\Installer\*"/>
      </Conditions>
    </FilePathRule>
    <FilePathRule Id="64ad46ff-0d71-4fa0-a30b-3f3d30c5433d" Name="(Default Rule) All Windows Installer files" Description="Allows members of the local Administrators group to run all Windows Installer files." UserOrGroupSid="S-1-5-32-544" Action="Allow">
      <Conditions>
        <FilePathCondition Path="*.*"/>
      </Conditions>
    </FilePathRule>
    <FilePublisherRule Id="599feb1b-4720-55b0-b5c1-3afc5924e9df" Name="Deny - DeskHop MSI" Description="Remote access product refused. CHG-0058" UserOrGroupSid="S-1-1-0" Action="Deny">
      <Conditions>
        <FilePublisherCondition PublisherName="O=DESKHOP GMBH, L=STUTTGART, C=DE" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
  </RuleCollection>
  <RuleCollection Type="Script" EnforcementMode="NotConfigured">
    <FilePathRule Id="06dce67b-934c-454f-a263-2515c8796a5d" Name="(Default Rule) All scripts located in the Program Files folder" Description="Allows members of the Everyone group to run scripts that are located in the Program Files folder." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%PROGRAMFILES%\*"/>
      </Conditions>
    </FilePathRule>
    <FilePathRule Id="9428c672-5fc3-47f4-808a-a0011f36dd2c" Name="(Default Rule) All scripts located in the Windows folder" Description="Allows members of the Everyone group to run scripts that are located in the Windows folder." UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%WINDIR%\*"/>
      </Conditions>
      <Exceptions>
        <FilePathCondition Path="%WINDIR%\Temp\*"/>
        <FilePathCondition Path="%WINDIR%\Tasks\*"/>
      </Exceptions>
    </FilePathRule>
    <FilePathRule Id="ed97d0cb-15ff-430f-b82c-8d7832957725" Name="(Default Rule) All scripts" Description="Allows members of the local Administrators group to run all scripts." UserOrGroupSid="S-1-5-32-544" Action="Allow">
      <Conditions>
        <FilePathCondition Path="*"/>
      </Conditions>
    </FilePathRule>
    <FilePathRule Id="af88fe60-0e88-58a3-b8b1-9105e703be47" Name="Logon scripts" Description="Drive and printer mapping at logon. CHG-0044" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="\\SCTD-DC01\NETLOGON\*"/>
      </Conditions>
    </FilePathRule>
    <FilePathRule Id="5ef32735-3d95-5996-8340-d1ce3330e211" Name="SCTD in-house scripts" Description="C:\SCTD\bin is read-only to staff. CHG-0047" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%OSDRIVE%\SCTD\bin\*"/>
      </Conditions>
    </FilePathRule>
  </RuleCollection>
</AppLockerPolicy>
```

## SCTD-STD-07\_Application-Control-Standard.docx

[Open the file](inputs/SCTD-STD-07_Application-Control-Standard.docx) · Word document, 38 KB

#### Application Control Standard

Salado Creek Technical Data, LLC, San Antonio, Texas  
SCTD-STD-07 Rev B. Effective 4 May 2026. Owner: Maxine Hicks

##### 1. What this covers

We write and illustrate maintenance manuals for Air Force ground equipment. Most of the source data is controlled unclassified information (CUI). Our contracts require that only approved programs run on the computers that hold it. This standard says how that is done on the eight staff workstations, SCTD-WS01 to WS08. The servers are covered by SCTD-STD-04.

##### 2. The register

The application register lists every program that has been approved, refused or retired, and who may use it. A program that is not on the register is not approved. Maxine Hicks approves additions on a software request (SR).

##### 3. How rules are written

3.1 Signed desktop programs are allowed by publisher and product. A rule that names only the publisher lets in everything that company makes, so it is not used to allow anything.

3.2 Unsigned programs are allowed by hash, one version at a time.

3.3 A program rule by folder is used only where ordinary users cannot write to the folder. If a folder rule takes in a subfolder users can write to, the subfolder is left out of the rule.

3.4 Rules are given to groups. They are not given to named people.

3.5 Where the register limits a program to certain groups, the rules hold it to those groups, wherever it is installed.

3.6 Where the register gives a minimum version, older versions do not run.

3.7 Each rule has a plain name, and the change or request number in its description. Rules for retired programs are taken out.

##### 4. Groups

The AppCtl groups follow the job a person is doing. The group file is the record of who is in them and Lucas Rose loads it into the directory. Group membership that was given for a set period is taken out when the period ends.

Contract staff are in AppCtl-Contractors as well as their working group.

##### 5. Separation of QA

A person in QA does not hold the programs used to change what QA checks. Looking at a graphic in a viewer is not changing it. The Operations and Compliance Manager can approve an exception in writing, with an end date.

##### 6. Watching and blocking

Each part of the policy is either watching (it logs what would have been stopped) or blocking.

| Part             | Now      | Next                         |
|------------------|----------|------------------------------|
| Programs (Exe)   | Watching | Blocking from 31 August 2026 |
| Installers (Msi) | Blocking | No change                    |
| Scripts          | Watching | Reviewed in October 2026     |

##### 7. Admin rights

Lucas Rose is the only person in the local Administrators group on the workstations. User Account Control stays on at its default level for everyone, including him. Programs and updates are put on by IT.

##### 8. Records

Every policy version is kept with its change record. The change record is written so that the President can read it. It says what changed, who is affected and how to go back.

## SR-2026-014\_Halyard-Plate.pdf

[Open the file](inputs/SR-2026-014_Halyard-Plate.pdf) · PDF, 4 KB

```
Salado Creek Technical Data, LLC
Software request SR-2026-014
Program
Halyard Plate 2026, release 26.2.1 build 4410
Vendor
Brightline Graphics AB, Gothenburg
Asked for by
Carlos Vandenberg, 24 July 2026
Replaces
IsoPlate 9. Brightline ends support 30 September 2026
For
Illustration. Two named-user licences: C. Vandenberg, E. Harris. Brightline audits by
machine and login
Where
C:\Program Files\Brightline\Halyard Plate 2026 on every PC used for writing, illustration or
QA
Trial
WS05 since 10 August, installed by L. Rose
Rollout
Weekend of 29 and 30 August, with IsoPlate removed
What is in the package
Module
What it does
Needed?
Plate editor (HalyardPlate)
Main program
Yes, illustrators
Batch (HalyardBatch)
Overnight exports
Yes, illustrators
Licence client (hplicd)
Made by Kestrel. The editor starts it and closes if it
does not answer
Yes
CGM converter (cgmconv)
The editor calls it on every CGM export. All our
deliveries are CGM
Yes
Symbol indexer (symidx)
Runs when a symbol is saved to the library
Yes
Viewer (HalyardView)
Opens plates read-only. Free, no licence client, runs on
its own. TechPub Studio will be pointed at it in place of
the IsoPlate viewer
Yes, writers,
illustrators, QA
Relay (HalyardRelay,
relayhost)
Shares the open drawing live through Brightline's
cloud. relayhost starts with the editor
No. Drawings would
leave our network.
M.H. 7 August
Macro console
Bundled Python 3.11 in the runtime folder, for user
macros
No. Nobody here
writes macros
Notes from the trial (L. Rose, 14 August)
The installer puts every module on every PC and there is no switch to leave any out. The vendor confirmed the
editor works normally with Relay and the macro console unavailable. Illustrators need to keep write access to the
Symbols folder because the editor saves the shared library there. The vendor ships a release about every three
months. Trial went well. Carlos has no complaints.
Decision
Approved
M. Hicks, 14 August 2026, with the limits above
```

## SR-2026-015\_BREXCheck.pdf

[Open the file](inputs/SR-2026-015_BREXCheck.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Salado Creek Technical Data, LLC
Software request SR-2026-015
Program
BREXCheck 5.4.0
Vendor
Lindqvist Data, Fort Worth. One-man company. Programs are not signed
Asked for by
Diana Nguyen, 5 August 2026
Replaces
5.2.0 and 5.3.2. Both produce false passes on nested warnings, fixed in 5.4.0. The
customer wants 5.4.0 results from 1 September
For
QA and writers. Writers check their own work packages before QA sees them
Where
C:\ProgramData\Lindqvist\BREXCheck. The installer does not offer another folder and the
program will not start from anywhere else
Rollout
Weekend of 29 and 30 August. Older copies removed
What is in the package
File
What it does
Needed?
brexcheck.exe
Runs the check. Called by brexgui and by valpack
Yes
brexgui.exe
The window people use
Yes
bxupdate.exe
Looks for a new release and replaces the other two files
No. IT puts releases
on, about one a month
Download check (L. Rose, 11 August)
Downloaded from the vendor site 11 August. Unpacked to \\SCTD-FS01\Staging\BREXCheck_5.4.0. Ran
Get-FileHash on all three programs and they match the vendor's sheet, attached as page 2. Virus scan clean.
Decision
Approved
M. Hicks, 14 August 2026

--- page 2 of 2 ---
LINDQVIST DATA
BREXCheck 5.4.0 release sheet, 7 August 2026
Fixes: nested warning and caution checks; table notes counted twice; long file names in reports.
File checksums (SHA-256, as given by certutil or Get-FileHash)
brexcheck.exe   2,841,088 bytes
f7b53893ca150021f7665e128f2d143f2e69da2c416ea184ec52fe320df4ab83
brexgui.exe   4,190,720 bytes
f2478834a65a8869097b21b1ef089dabda9840c0013f5e3d55c13f21a8e16557
bxupdate.exe   612,864 bytes
c8723cd30b73e34f0e4f22dad2ef6f3a6c956a7ecadf8811d9b3bed7ea6162e3
Questions: the number on your invoice. I answer most evenings.
```

## appctl-groups.csv

[Open the file](inputs/appctl-groups.csv) · CSV table, 1 KB

| Group | Member | Added | Ticket | Note |
|---|---|---|---|---|
| AppCtl-Authoring | afox | 2026-01-12 | CHG-0045 |   |
| AppCtl-Illustration | cvandenberg | 2026-01-12 | CHG-0045 |   |
| AppCtl-Illustration | eharris | 2026-01-12 | CHG-0045 |   |
| AppCtl-Illustration | aharrison | 2026-03-30 | CHG-0064 | contract to 7/31 |
| AppCtl-QA | dnguyen | 2026-01-12 | CHG-0045 |   |
| AppCtl-QA | afox | 2026-05-08 | CHG-0071 | covering for DN 5/11 - 5/22 |
| AppCtl-IT | lrose | 2026-01-12 | CHG-0045 |   |
| AppCtl-Contractors | aharrison | 2026-03-30 | CHG-0064 | contract to 7/31 |

## application-register.xlsx

[Open the file](inputs/application-register.xlsx) · Excel workbook, 46 KB

**Sheet: Register**

| Program | Publisher | Who may use | Minimum version | Installed in | Status | Ref | Notes |
|---|---|---|---|---|---|---|---|
| Acrobat DC | Adobe | All staff |   | Program Files | Approved |   |   |
| 7-Zip | Igor Pavlov | All staff |   | Program Files | Approved |   |   |
| Google Chrome | Google | All staff |   | Program Files | Approved |   |   |
| Microsoft Edge | Microsoft | All staff |   | Program Files (x86) | Approved |   |   |
| Microsoft 365 desktop apps | Microsoft | All staff |   | Program Files | Approved |   | Word, Excel, Outlook |
| Microsoft Teams | Microsoft | All staff |   | Windows app | Approved | CHG-0059 | Meetings the customer hosts |
| Windows and the apps that come with it | Microsoft | All staff |   | Windows | Approved |   | Notepad, Calculator, Snipping Tool, Photos, Terminal, Settings |
| TechPub Studio 14 | Corvane Systems | All staff |   | Program Files (x86) | Approved | CHG-0045 | Floating licence. Includes the pubmerge page merger. Updates are put on by IT |
| Halyard Plate 2026 | Brightline Graphics | Illustration |   | Program Files | Approved from 8/31 | SR-2026-014 | Plate editor and batch. See SR for modules |
| Halyard View | Brightline Graphics | Authoring, Illustration, QA |   | Program Files | Approved from 8/31 | SR-2026-014 | Comes with Halyard Plate |
| IsoPlate 9 | Brightline Graphics | Illustration (viewer: all) |   | Program Files | Retire 8/29 | CHG-0045 | Replaced by Halyard Plate |
| BREXCheck | Lindqvist Data | Authoring, QA |   | ProgramData | Approved, 5.4.0 from 8/31 | SR-2026-015 | 5.2.0 and 5.3.2 come off when 5.4.0 goes on |
| PlateSplit 1.3 | unsigned, freeware | Illustration |   | C:\\Plates\\tools | Approved | CHG-0066 | Splits foldouts to plates |
| cgmfix 0.9 | unsigned |   |   | C:\\Plates\\tools | Retired 2/27/2026 | CHG-0052 |   |
| Visual Studio Code | Microsoft | QA |   | User profile | Approved | CHG-0060 | For the validation scripts |
| Perch Meetings | Perch Software | All staff | 5.16.2 | User profile | Approved | CHG-0061 | Updates itself if the user lets it |
| Perch Assist | Perch Software |   |   | User profile | Refused | CHG-0062 | Lets the other side drive the PC |
| TransitLock client | Meridian Secure Transfer (was TransitLock Inc.) | All staff, not contractors |   | User profile | Approved | CHG-0049 | Company sold in June, 8.1 is the first release in the new name. WS03 and WS07 done 8/10, WS01 and WS02 stay on 8.0.4 until the customer moves its side in October |
| Arklow Backup Agent | Arklow Data | All staff |   | ProgramData | Approved | CHG-0046 | Tray icon on every PC. Agent folder is admin-write only |
| Arklow Restore Console | Arklow Data | IT |   | Program Files | Approved | CHG-0046 | Restores any folder on the file server. Goes on with the agent, cannot be left out |
| Northgate plotter driver | Northgate Plotters | All staff |   | C:\\Windows\\PlotDrv | Approved | CHG-0048 | WS05 and WS06. plotmon runs at logon |
| cuistamp | in-house | All staff |   | C:\\SCTD\\bin | Approved | CHG-0047 | Puts the CUI banner on page files |
| Sysinternals: Process Explorer, Process Monitor, Autoruns, TCPView | Microsoft | IT |   | C:\\Tools | Approved | CHG-0055 | PsExec is in the same download. Not approved |
| DeskHop | DeskHop GmbH |   |   |   | Refused | CHG-0058 | Remote access |
| GrammarPal | GrammarPal Inc. |   |   |   | Refused | CHG-0068 | Sends the text to their servers |
| OneDrive | Microsoft |   |   | User profile | Refused | CHG-0051 | Customer data stays on SCTD-FS01 |

**Sheet: Change log**

| Ref | Date | Policy version | What was done | By |
|---|---|---|---|---|
| CHG-0043 | 2026-01-12 | 1.0 | First policy. Windows default rules, all collections watching only | LR |
| CHG-0044 | 2026-01-12 | 1.0 | Logon scripts from SCTD-DC01 | LR |
| CHG-0045 | 2026-01-12 | 1.0 | AppCtl groups created, members loaded | LR |
| CHG-0046 | 2026-01-14 | 1.1 | Arklow agent | LR |
| CHG-0047 | 2026-01-14 | 1.1 | C:\\SCTD\\bin programs and scripts | LR |
| CHG-0048 | 2026-01-14 | 1.1 | Northgate plotter driver checked, covered by the Windows rule | LR |
| CHG-0049 | 2026-01-20 | 1.1 | TransitLock client, contractors blocked | LR |
| CHG-0051 | 2026-01-27 | - | OneDrive refused | MH |
| CHG-0052 | 2026-02-09 | 1.2 | cgmfix for the WP 0031 batch, temp illustrator's login only. Batch finished 2/27, login deleted | LR |
| CHG-0053 | 2026-02-09 | 1.2 | QA kept out of the illustration programs | LR |
| CHG-0055 | 2026-02-16 | 1.2 | C:\\Tools for IT | LR |
| CHG-0057 | 2026-03-02 | 1.3 | BREXCheck 5.2.0 for QA | LR |
| CHG-0058 | 2026-03-02 | 1.3 | DeskHop refused, installer blocked. Installer rules set to block | LR |
| CHG-0059 | 2026-03-04 | - | Teams approved | MH |
| CHG-0060 | 2026-03-09 | - | VS Code approved for QA | MH |
| CHG-0061 | 2026-03-10 | 1.4 | Perch Meetings. Builds before 5.16.2 can be taken over by a meeting invite, so they are not to run | LR |
| CHG-0062 | 2026-03-10 | 1.4 | Perch Assist blocked | LR |
| CHG-0064 | 2026-03-30 | - | A. Harrison added to groups | LR |
| CHG-0066 | 2026-04-02 | 1.5 | PlateSplit 1.3 for the foldout contract | LR |
| CHG-0068 | 2026-04-21 | - | GrammarPal refused | MH |
| CHG-0071 | 2026-05-08 | - | A. Fox added to QA for Diana's leave | LR |
| CHG-0073 | 2026-05-18 | 1.6 | Rule names tidied. No change to what runs | LR |
| CHG-0079 | 2026-07-20 | 1.7 | New domain controller. Policy rebuilt on it from the saved copy. No rules changed | LR |

**Sheet: Open items**

| No. | Opened | From | What they said | Status |
|---|---|---|---|---|
| OI-27 | 2026-07-06 | Maxine | Who signs for the new DC warranty? | Closed 7/8 |
| OI-28 | 2026-07-13 | Diana | C:\\Validation is full on WS07 | Closed 7/14, LR cleared old packages |
| OI-29 | 2026-07-21 | Carl | Perch is flagged for everybody but me and Maxine | Open |
| OI-30 | 2026-07-21 | Diana | valpack.ps1 stops at the third step. "Cannot invoke method. Method invocation is supported only on core types in this language mode." Same script ran Friday 7/17 | Open |
| OI-31 | 2026-07-28 | Lucas | My tools in C:\\Tools come up as flagged when I double-click them. From an admin prompt the same file is fine. I am a local admin on every PC so the admin rule should have me either way | Open |
| OI-32 | 2026-07-30 | Alice | The graphics viewer comes up flagged when Studio opens it. Carlos doesn't get that | Open |
| OI-33 | 2026-08-03 | Carlos | PlateSplit flagged on WS05. Ran fine for Austin on WS08 | Open |
| OI-34 | 2026-08-05 | Lucas | Rebuild WS08 for Adaeze, wipe Austin's profile | Closed 8/12 |
| OI-35 | 2026-08-11 | Alice | TransitLock flagged since the upgrade, Diana's too | Open |
| OI-36 | 2026-08-12 | Emily | Plotter on WS06 needs a new roll | Closed 8/12 |

## applocker-events\_2026-07-27\_to\_2026-08-14.csv

[Open the file](inputs/applocker-events_2026-07-27_to_2026-08-14.csv) · CSV table, 2.7 MB

| TimeCreated | Id | MachineName | PolicyName | UserSid | RuleId | RuleName | FilePath | FileHash | Fqbn | ProcessId |
|---|---|---|---|---|---|---|---|---|---|---|
| 8/14/2026 4:40:37 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 25608 |
| 8/14/2026 4:38:15 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\SIHOST.EXE | 362929428B3932DE6BF0A001AE9641D87B563A59F1B1630B1DD1DAFF0BE661D0 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\SIHOST.EXE\\10.0.26200.8655 | 9056 |
| 8/14/2026 4:29:44 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 17920 |
| 8/14/2026 4:28:49 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\SIHOST.EXE | 362929428B3932DE6BF0A001AE9641D87B563A59F1B1630B1DD1DAFF0BE661D0 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\SIHOST.EXE\\10.0.26200.8655 | 7252 |
| 8/14/2026 4:25:43 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\SEARCHFILTERHOST.EXE | E5B0DBA6430809D1653E7FE77B6F46EFC94459D8E9D4E3D77B917A9B0514E4B7 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\SEARCHFILTERHOST.EXE\\10.0.26200.8655 | 12152 |
| 8/14/2026 4:13:23 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPSRENDER.EXE | 8C14F8F023490C2447095ABE19D3E37DDCD81600D0D175B08E6EE7D7B3BA68AB | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPSRENDER.EXE\\14.1.3.0 | 11384 |
| 8/14/2026 4:11:24 PM | 8003 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {00000000-0000-0000-0000-000000000000} | - | %OSDRIVE%\\USERS\\DNGUYEN\\APPDATA\\LOCAL\\PROGRAMS\\MICROSOFT VS CODE\\CODE.EXE | 28717A5F337736BB81130B1C16ED9DBF947A37F99071D83F477F4CD44A477494 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\VISUAL STUDIO CODE\\CODE.EXE\\1.116.1.0 | 6584 |
| 8/14/2026 4:09:49 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 24024 |
| 8/14/2026 4:09:25 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 9156 |
| 8/14/2026 4:07:16 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\GPUPDATE.EXE | 4478E7CD3573FFA47393C9C5B5AF83999FF183DA6FD78F4C4CE3E2900047227D | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\GPUPDATE.EXE\\10.0.26200.8655 | 6312 |
| 8/14/2026 4:06:38 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\ADOBE\\ACROBAT DC\\ACROBAT\\ACROBAT.EXE | 6216F6B06CBE454EFD7E416186F4B299A78F98FDA36C511761D04FE3A9E835D9 | O=ADOBE INC., L=SAN JOSE, S=CA, C=US\\ADOBE ACROBAT\\ACROBAT.EXE\\26.1.21140.0 | 14376 |
| 8/14/2026 4:06:32 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\USEREXT\\PUBMERGE.EXE | BF8C1398DEA0FC5B5097FFAC077941ED77531A1781EBAC8B53405A569B53FFBE | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\PUBMERGE.EXE\\14.1.3.0 | 17112 |
| 8/14/2026 4:05:18 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\CTFMON.EXE | 64891BF2AD0BBEEF54C2BF7CF5E5E8C551852ED58484DB7973AA8D5EA21F2ECB | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\CTFMON.EXE\\10.0.26200.8655 | 5840 |
| 8/14/2026 4:04:55 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\SVCHOST.EXE | 92C47228480873EEB300A16C70DC30FB5EC3D4A57DBFA42D17351F0385397E5C | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\SVCHOST.EXE\\10.0.26200.8655 | 15456 |
| 8/14/2026 4:03:44 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\BACKGROUNDTASKHOST.EXE | 0FDCE961BE6740CC840B080CAB9517436EF114ECD51A8B6E4083B44D7C1CAE55 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\BACKGROUNDTASKHOST.EXE\\10.0.26200.8655 | 1504 |
| 8/14/2026 3:56:34 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\XCOPY.EXE | ACE6695E8BEDE8CCA425EED2EF2D0E8D7C0ACE95E207F2A0B250339F03086A38 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\XCOPY.EXE\\10.0.26200.8655 | 21420 |
| 8/14/2026 3:52:37 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\RUNTIMEBROKER.EXE | A25CE334C773EAF47D58AB923CB7C84DF0F3346D43F47886F14FF57420B06005 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\RUNTIMEBROKER.EXE\\10.0.26200.8655 | 25568 |
| 8/14/2026 3:51:32 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\WSCRIPT.EXE | 40F205760035B198639975330DB44DF787E86B98AC9D15C6AADFEA9112FD3770 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\WSCRIPT.EXE\\10.0.26200.8655 | 11644 |
| 8/14/2026 3:49:03 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\BACKGROUNDTASKHOST.EXE | 0FDCE961BE6740CC840B080CAB9517436EF114ECD51A8B6E4083B44D7C1CAE55 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\BACKGROUNDTASKHOST.EXE\\10.0.26200.8655 | 19676 |
| 8/14/2026 3:47:30 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\CTFMON.EXE | 64891BF2AD0BBEEF54C2BF7CF5E5E8C551852ED58484DB7973AA8D5EA21F2ECB | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\CTFMON.EXE\\10.0.26200.8655 | 28692 |
| 8/14/2026 3:44:29 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\NOTEPAD.EXE | 2B24E9CF9638D53810A4F76D3A6082E43B5F204EF7F3DA891663F27E40858C2D | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\NOTEPAD.EXE\\10.0.26200.8655 | 13632 |
| 8/14/2026 3:38:40 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\WHOAMI.EXE | 5A1DC1F700B2273D96D123D96BB85917BA8AE6B0A373BB7AD9569DE3BCCE87B4 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\WHOAMI.EXE\\10.0.26200.8655 | 6328 |
| 8/14/2026 3:37:41 PM | 8002 | SCTD-WS02 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1105 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\MMC.EXE | 30A2A6E403C93EC52DBBC5596F76AB8C296FC0A40A7674496D0C69C28273734B | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\MMC.EXE\\10.0.26200.8655 | 11368 |
| 8/14/2026 3:34:08 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 5708 |
| 8/14/2026 3:33:36 PM | 8002 | SCTD-WS01 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1104 | {a1db7b02-afea-5df7-af56-64c90701b69c} | Perch Meetings 5.16.2 and later | %OSDRIVE%\\USERS\\CSANDERS\\APPDATA\\LOCAL\\PERCH\\PERCH.EXE | 6E22B7B291BEC8A541D285C7C7DE815EBF4D64F3C7318670CB8CAD923BF78C7D | O=PERCH SOFTWARE INC., L=AUSTIN, S=TEXAS, C=US\\PERCH MEETINGS\\PERCH.EXE\\5.12.0.0 | 24004 |
| 8/14/2026 3:33:05 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\ROBOCOPY.EXE | 70FA8CAC474564CAC08CD282261225E53E663703660725A286E2173348934265 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\ROBOCOPY.EXE\\10.0.26200.8655 | 22576 |
| 8/14/2026 3:32:42 PM | 8002 | SCTD-WS05 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1112 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 24924 |
| 8/14/2026 3:28:10 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\RUNTIMEBROKER.EXE | A25CE334C773EAF47D58AB923CB7C84DF0F3346D43F47886F14FF57420B06005 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\RUNTIMEBROKER.EXE\\10.0.26200.8655 | 12088 |
| 8/14/2026 3:27:14 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 12440 |
| 8/14/2026 3:26:06 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPS.EXE | B88F5AEEC921BB21AFF03392708C4D9B8F3CEE1FD8BEB6CB00A36B83F8D645D1 | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPS.EXE\\14.1.3.0 | 26224 |
| 8/14/2026 3:24:25 PM | 8002 | SCTD-WS05 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1112 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPS.EXE | B88F5AEEC921BB21AFF03392708C4D9B8F3CEE1FD8BEB6CB00A36B83F8D645D1 | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPS.EXE\\14.1.3.0 | 25160 |
| 8/14/2026 3:23:54 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\TASKMGR.EXE | 97C9055642504C891D3104DEAA1F30A29A0EB358511B6B2129DB258754688F45 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\TASKMGR.EXE\\10.0.26200.8655 | 19168 |
| 8/14/2026 3:21:43 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\CONHOST.EXE | BA703ED869D0F5853925E5B3C588B8C9A41B16DFBC6E6B7D7E02C8A60649BCD2 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\CONHOST.EXE\\10.0.26200.8655 | 22100 |
| 8/14/2026 3:21:11 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %WINDIR%\\SPLWOW64.EXE | 10B1D71F8B195BED4ADD5AA121FA6D40855297983583454A1100866D7635F619 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\SPLWOW64.EXE\\10.0.26200.8655 | 17776 |
| 8/14/2026 3:15:23 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\CMD.EXE | 6A8F6FB6F88230A5A6BF00F631F2EF9FAF0A2C4AEA3EE93158485EA23111FAD2 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\CMD.EXE\\10.0.26200.8655 | 13388 |
| 8/14/2026 3:13:43 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\TASKMGR.EXE | 97C9055642504C891D3104DEAA1F30A29A0EB358511B6B2129DB258754688F45 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\TASKMGR.EXE\\10.0.26200.8655 | 23196 |
| 8/14/2026 3:13:27 PM | 8002 | SCTD-WS03 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1108 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\CREDENTIALUIBROKER.EXE | F26B5A3E8163E301C369D1B5C2F20389675536514F450A1D2C9511FAF21A1905 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\CREDENTIALUIBROKER.EXE\\10.0.26200.8655 | 11756 |
| 8/14/2026 3:13:27 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | 370D1D7A6ABCDA1E488B017171D1FEF239D8B4EAEB77EC37D6C32536B474163C | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\ISOPLATE VIEWER\\ISOVIEW.EXE\\9.4.0.2207 | 5992 |
| 8/14/2026 3:13:22 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\RUNDLL32.EXE | 869B44312044F2930468511F2F827EF881FE2E99D398FE50E9930E0D3A52D910 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\RUNDLL32.EXE\\10.0.26200.8655 | 26500 |
| 8/14/2026 3:13:08 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\NET.EXE | FC28BDCDF975E8D96E730BB3B0847C9F672F1902EB237D27DF31CA7F3D6B03D1 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\NET.EXE\\10.0.26200.8655 | 3912 |
| 8/14/2026 3:12:39 PM | 8002 | SCTD-WS02 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1105 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 21464 |
| 8/14/2026 3:12:24 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 2068 |
| 8/14/2026 3:11:23 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPS.EXE | B88F5AEEC921BB21AFF03392708C4D9B8F3CEE1FD8BEB6CB00A36B83F8D645D1 | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPS.EXE\\14.1.3.0 | 4572 |
| 8/14/2026 3:11:01 PM | 8002 | SCTD-WS06 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1113 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPS.EXE | B88F5AEEC921BB21AFF03392708C4D9B8F3CEE1FD8BEB6CB00A36B83F8D645D1 | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPS.EXE\\14.1.3.0 | 4568 |
| 8/14/2026 3:10:32 PM | 8002 | SCTD-WS05 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1112 | {921cc481-6e17-4653-8f75-050b80acca20} | (Default Rule) All files located in the Program Files folder | %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE | 1F00C879A6AC053CEF5494BBC168880FA2262ADDD54735D8DF2CBA90ACD59C68 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT EDGE\\MSEDGE.EXE\\151.0.4211.72 | 24536 |
| 8/14/2026 3:09:02 PM | 8002 | SCTD-WS07 | EXE | S-1-5-21-2718840955-1130422761-3904417286-1117 | {a61c8b2c-a319-4cd0-9690-d2177cad7b51} | (Default Rule) All files located in the Windows folder | %SYSTEM32%\\WSCRIPT.EXE | 40F205760035B198639975330DB44DF787E86B98AC9D15C6AADFEA9112FD3770 | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\MICROSOFT® WINDOWS® OPERATING SYSTEM\\WSCRIPT.EXE\\10.0.26200.8655 | 26284 |

… (the rest is in the original file)

## applocker-fileinfo\_2026-08-17.csv

[Open the file](inputs/applocker-fileinfo_2026-08-17.csv) · CSV table, 10 KB

| Computer | Path | Publisher | Hash | SourceFileName | SourceFileLength |
|---|---|---|---|---|---|
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\BIN\\HALYARDPLATE.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\HALYARD PLATE\\HALYARDPLATE.EXE\\26.2.1.4410 | SHA256 0xF09927094B29D5150F2BD30EE52E9C80C67AE9E6725578FA4A0C02C9F58B50CC | halyardplate.exe | 6827840 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\BIN\\HALYARDBATCH.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\HALYARD PLATE\\HALYARDBATCH.EXE\\26.2.1.4410 | SHA256 0x59BCA6DFE46B83367A58B8FAC1E63C4847C93D2A6E3F9824FA2E542637CB52FA | halyardbatch.exe | 5940992 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\BIN\\HALYARDVIEW.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\HALYARD VIEW\\HALYARDVIEW.EXE\\26.2.1.4410 | SHA256 0xC0D39830DB15447AC39385E142D3679473A127E3B2309F674349028BB0A91915 | halyardview.exe | 3697080 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\BIN\\HPLICD.EXE | O=KESTREL LICENSING LTD, L=READING, C=GB\\KESTREL LICENSE CLIENT\\HPLICD.EXE\\11.19.2.0 | SHA256 0x5F2639AACD4A02FC666131755650A70BEACD2FDF7937870696EA4D0B576EA59F | hplicd.exe | 6295704 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\BIN\\CGMCONV.EXE |   | SHA256 0xAFDFA8668A91613197796D7719FCCFC4A1FEBC4BB893A9202BE6FF358D77E88F | cgmconv.exe | 2586056 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\RELAY\\HALYARDRELAY.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\HALYARD PLATE\\HALYARDRELAY.EXE\\26.2.1.4410 | SHA256 0x3CA46D1BB0C1300413413728BD44B9157CBF013F5AB06C34E760D2BB76A34D4B | halyardrelay.exe | 4034248 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\RELAY\\RELAYHOST.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\HALYARD PLATE\\RELAYHOST.EXE\\26.2.1.4410 | SHA256 0x82A34B02A0268F7A2BDB7066F96F5A8C3279B267F34B6DE6561AE0A1CE0E092A | relayhost.exe | 8621480 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\SYMBOLS\\SYMIDX.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\HALYARD PLATE\\SYMIDX.EXE\\26.2.1.4410 | SHA256 0x21EFDE5E34C77C9466445652B0154C9F42C5C690B3A209AB96A9C6091A3F46A4 | symidx.exe | 2284088 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\RUNTIME\\PYTHON.EXE | O=PYTHON SOFTWARE FOUNDATION, L=BEAVERTON, S=OREGON, C=US\\PYTHON\\PYTHON.EXE\\3.11.9150.1013 | SHA256 0x608933EFD5216D6CA001C172A3598EC1AE2B35D5A95894C575CD1A7BA5B7D637 | python.exe | 6386576 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\RUNTIME\\PYTHONW.EXE | O=PYTHON SOFTWARE FOUNDATION, L=BEAVERTON, S=OREGON, C=US\\PYTHON\\PYTHONW.EXE\\3.11.9150.1013 | SHA256 0xA07AA1EFA71020F1E95E6AFA5B3FCDDF882AF989F60024CD47D635F0FD94F2EA | pythonw.exe | 1577152 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOPLATE.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\ISOPLATE\\ISOPLATE.EXE\\9.4.0.2207 | SHA256 0xB6BCE5F941F5F6DF1BED3F3A8368ADAE24990E763BAF57C35C4920A3A6EF50B8 | isoplate.exe | 3035904 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOBATCH.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\ISOPLATE\\ISOBATCH.EXE\\9.4.0.2207 | SHA256 0x1F30EC65DA711D82A5C6DD518DC21EF608A6A1860E25CE4AA67E7436A8986815 | isobatch.exe | 2104136 |
| SCTD-WS05 | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\ISOPLATE VIEWER\\ISOVIEW.EXE\\9.4.0.2207 | SHA256 0x370D1D7A6ABCDA1E488B017171D1FEF239D8B4EAEB77EC37D6C32536B474163C | isoview.exe | 3667832 |
| SCTD-WS05 | %WINDIR%\\PLOTDRV\\PLOTMON.EXE | O=NORTHGATE PLOTTERS INC., L=GRAND RAPIDS, S=MICHIGAN, C=US\\NORTHGATE PLOT MONITOR\\PLOTMON.EXE\\7.2.0.55 | SHA256 0xE0C22426755DCC6DB8C23B9C55BDFFAE7D0A51D9338A1A9F1784570C2F943408 | plotmon.exe | 5789760 |
| SCTD-WS05 | %OSDRIVE%\\PLATES\\TOOLS\\PLATESPLIT.EXE |   | SHA256 0x9DCAF11827CA50B0ADBD8C0622BE2329831E948653D25F40814CA40B9C0E7AD1 | platesplit.exe | 418304 |
| SCTD-WS05 | %OSDRIVE%\\PLATES\\TOOLS\\CGMFIX.EXE |   | SHA256 0x51E62BD994CFA4BB368F5D9970626299E162D0FD50DCE85D527C2C7A7B82A47A | cgmfix.exe | 233472 |
| SCTD-WS05 | %PROGRAMFILES%\\ARKLOW\\RESTORE CONSOLE\\ARKRESTORE.EXE | O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US\\ARKLOW RESTORE CONSOLE\\ARKRESTORE.EXE\\12.3.1.0 | SHA256 0x1DB9828145DC1F76A2883C152C13E7B03326E515E4B8110110974B57B94CA274 | arkrestore.exe | 2008032 |
| SCTD-WS05 | %OSDRIVE%\\PROGRAMDATA\\ARKLOW\\AGENT\\ARKTRAY.EXE | O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US\\ARKLOW BACKUP AGENT\\ARKTRAY.EXE\\12.3.1.0 | SHA256 0x857516A4AD2BB6F6E4BE25736540D350968FB863E6201990AA8A8194A8FF3EDF | arktray.exe | 8806256 |
| SCTD-WS05 | %OSDRIVE%\\SCTD\\BIN\\CUISTAMP.EXE |   | SHA256 0x71A2E114009A3EDE23986575E53FE0953812721D737500A9AEBABA535BF92960 | cuistamp.exe | 7507264 |
| SCTD-WS05 | %OSDRIVE%\\USERS\\CVANDENBERG\\APPDATA\\LOCAL\\PERCH\\PERCH.EXE | O=PERCH SOFTWARE INC., L=AUSTIN, S=TEXAS, C=US\\PERCH MEETINGS\\PERCH.EXE\\5.17.3.0 | SHA256 0x2DE49FB1B6B43F09F19DAF7A5478A854879E4312725B15FCCB4B2E8C90A78A14 | perch.exe | 3067640 |
| SCTD-WS03 | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPS.EXE | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPS.EXE\\14.1.3.0 | SHA256 0xB88F5AEEC921BB21AFF03392708C4D9B8F3CEE1FD8BEB6CB00A36B83F8D645D1 | tps.exe | 3155320 |
| SCTD-WS03 | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\BIN\\TPSRENDER.EXE | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\TPSRENDER.EXE\\14.1.3.0 | SHA256 0x8C14F8F023490C2447095ABE19D3E37DDCD81600D0D175B08E6EE7D7B3BA68AB | tpsrender.exe | 240408 |
| SCTD-WS03 | %PROGRAMFILES%\\CORVANE\\TECHPUB STUDIO\\USEREXT\\PUBMERGE.EXE | O=CORVANE SYSTEMS INC., L=HUNTSVILLE, S=ALABAMA, C=US\\TECHPUB STUDIO\\PUBMERGE.EXE\\14.1.3.0 | SHA256 0xBF8C1398DEA0FC5B5097FFAC077941ED77531A1781EBAC8B53405A569B53FFBE | pubmerge.exe | 3613232 |
| SCTD-WS03 | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE\\ISOPLATE VIEWER\\ISOVIEW.EXE\\9.4.0.2207 | SHA256 0x370D1D7A6ABCDA1E488B017171D1FEF239D8B4EAEB77EC37D6C32536B474163C | isoview.exe | 3667832 |
| SCTD-WS03 | %OSDRIVE%\\PROGRAMDATA\\ARKLOW\\AGENT\\ARKTRAY.EXE | O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US\\ARKLOW BACKUP AGENT\\ARKTRAY.EXE\\12.3.1.0 | SHA256 0x857516A4AD2BB6F6E4BE25736540D350968FB863E6201990AA8A8194A8FF3EDF | arktray.exe | 8806256 |
| SCTD-WS03 | %OSDRIVE%\\SCTD\\BIN\\CUISTAMP.EXE |   | SHA256 0x71A2E114009A3EDE23986575E53FE0953812721D737500A9AEBABA535BF92960 | cuistamp.exe | 7507264 |
| SCTD-WS03 | %OSDRIVE%\\USERS\\AFOX\\APPDATA\\LOCAL\\TRANSITLOCK\\TLCLIENT.EXE | O=MERIDIAN SECURE TRANSFER LLC, L=DENVER, S=COLORADO, C=US\\TRANSITLOCK CLIENT\\TLCLIENT.EXE\\8.1.0.0 | SHA256 0x8A9808F9BF9EDA655E6D57A274FB95277070AB191929B3C9FBC0FAFD438BD50F | tlclient.exe | 142888 |
| SCTD-WS03 | %OSDRIVE%\\USERS\\AFOX\\APPDATA\\LOCAL\\PERCH\\PERCH.EXE | O=PERCH SOFTWARE INC., L=AUSTIN, S=TEXAS, C=US\\PERCH MEETINGS\\PERCH.EXE\\5.17.3.0 | SHA256 0x2DE49FB1B6B43F09F19DAF7A5478A854879E4312725B15FCCB4B2E8C90A78A14 | perch.exe | 3067640 |
| SCTD-WS07 | %OSDRIVE%\\PROGRAMDATA\\LINDQVIST\\BREXCHECK\\BREXCHECK.EXE |   | SHA256 0x14C29F2A656C4A784D43C78B96FBDDBAFB5D6F013580E8D3C2F0B42A6C81F288 | brexcheck.exe | 2839552 |
| SCTD-WS07 | %OSDRIVE%\\PROGRAMDATA\\LINDQVIST\\BREXCHECK\\BREXGUI.EXE |   | SHA256 0xE48C64F9CAF49558D899BCC60794C0EFE02C335B5544542352D64D4086118BFF | brexgui.exe | 4188160 |
| SCTD-WS07 | %OSDRIVE%\\USERS\\DNGUYEN\\APPDATA\\LOCAL\\PROGRAMS\\MICROSOFT VS CODE\\CODE.EXE | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\VISUAL STUDIO CODE\\CODE.EXE\\1.116.1.0 | SHA256 0x28717A5F337736BB81130B1C16ED9DBF947A37F99071D83F477F4CD44A477494 | code.exe | 2710488 |
| SCTD-WS07 | %OSDRIVE%\\USERS\\DNGUYEN\\APPDATA\\LOCAL\\TRANSITLOCK\\TLCLIENT.EXE | O=MERIDIAN SECURE TRANSFER LLC, L=DENVER, S=COLORADO, C=US\\TRANSITLOCK CLIENT\\TLCLIENT.EXE\\8.1.0.0 | SHA256 0x8A9808F9BF9EDA655E6D57A274FB95277070AB191929B3C9FBC0FAFD438BD50F | tlclient.exe | 142888 |
| SCTD-WS04 | %OSDRIVE%\\TOOLS\\PROCEXP64.EXE | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\SYSINTERNALS PROCESS EXPLORER\\PROCEXP64.EXE\\17.6.0.0 | SHA256 0x157B6997C3AF19C8F1F23E19FD450FFABE9EC06B175DDBC2E39ABE98F7B7977A | procexp64.exe | 1467848 |
| SCTD-WS04 | %OSDRIVE%\\TOOLS\\PROCMON64.EXE | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\SYSINTERNALS PROCMON\\PROCMON64.EXE\\4.1.0.0 | SHA256 0xD9AA5C49E4D9AB0DE70752C9E6D454809B802F9DBEA9A67F2D6A4E7F01A2E1E3 | procmon64.exe | 5324920 |
| SCTD-WS04 | %OSDRIVE%\\TOOLS\\AUTORUNS64.EXE | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\SYSINTERNALS AUTORUNS\\AUTORUNS64.EXE\\14.11.0.0 | SHA256 0x9437AA92E4EAE9C0BA856325017E67F7E70E7448BF2177E34A6AE47DB1584F5D | autoruns64.exe | 773576 |
| SCTD-WS04 | %OSDRIVE%\\TOOLS\\TCPVIEW64.EXE | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\SYSINTERNALS TCPVIEW\\TCPVIEW64.EXE\\4.19.0.0 | SHA256 0x0B2279A699D31253525F5A420C94932A0F7A71E1A9EE8F6EFD9675E587F105F6 | tcpview64.exe | 789720 |
| SCTD-WS04 | %OSDRIVE%\\TOOLS\\PSEXEC64.EXE | O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US\\SYSINTERNALS PSEXEC\\PSEXEC64.EXE\\2.43.0.0 | SHA256 0xB47BBC75A8570EC4814C29192E6786CBD48118B51413FF257325F0BB66459404 | psexec64.exe | 2888152 |
| SCTD-WS04 | %PROGRAMFILES%\\ARKLOW\\RESTORE CONSOLE\\ARKRESTORE.EXE | O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US\\ARKLOW RESTORE CONSOLE\\ARKRESTORE.EXE\\12.3.1.0 | SHA256 0x1DB9828145DC1F76A2883C152C13E7B03326E515E4B8110110974B57B94CA274 | arkrestore.exe | 2008032 |
| SCTD-WS01 | %OSDRIVE%\\USERS\\CSANDERS\\APPDATA\\LOCAL\\PERCH\\PERCH.EXE | O=PERCH SOFTWARE INC., L=AUSTIN, S=TEXAS, C=US\\PERCH MEETINGS\\PERCH.EXE\\5.12.0.0 | SHA256 0x6E22B7B291BEC8A541D285C7C7DE815EBF4D64F3C7318670CB8CAD923BF78C7D | perch.exe | 7277840 |
| SCTD-WS01 | %OSDRIVE%\\USERS\\CSANDERS\\APPDATA\\LOCAL\\TRANSITLOCK\\TLCLIENT.EXE | O=TRANSITLOCK INC., L=DENVER, S=COLORADO, C=US\\TRANSITLOCK CLIENT\\TLCLIENT.EXE\\8.0.4.0 | SHA256 0x22ED98F7F65A4F713BBB291057B5DBCF7FB793822149EA9D522032634EEA92DA | tlclient.exe | 2349048 |
| SCTD-FS01 | \\\\SCTD-FS01\\STAGING\\BREXCHECK\_5.4.0\\BREXCHECK.EXE |   | SHA256 0xE9104900CF18F5DA40BE7C5ADB58074CE97A3053C605992956E234F3272BC73C | brexcheck.exe | 2841088 |
| SCTD-FS01 | \\\\SCTD-FS01\\STAGING\\BREXCHECK\_5.4.0\\BREXGUI.EXE |   | SHA256 0x3DC1E21940F9C0DAC2155A787F5A25E745F43E372544EBD5A0551597F0CBCBAF | brexgui.exe | 4190720 |
| SCTD-FS01 | \\\\SCTD-FS01\\STAGING\\BREXCHECK\_5.4.0\\BXUPDATE.EXE |   | SHA256 0x2AB463C05B68DF6E4278D54CCDC7B9352AEEF7EA1DFE91E2DC71740879E7F80A | bxupdate.exe | 612864 |

## appx-packages\_WS05.txt

[Open the file](inputs/appx-packages_WS05.txt) · text, 4 KB

```
PS C:\> Get-AppxPackage -AllUsers | Where-Object { -not $_.IsFramework } | Select Name, Publisher, Version, PackageFamilyName, SignatureKind | Format-List

# SCTD-WS05, 8/17/2026 LR

Name              : Microsoft.Windows.StartMenuExperienceHost
Publisher         : CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 10.0.26200.8655
PackageFamilyName : Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy
SignatureKind     : System

Name              : Microsoft.Windows.ShellExperienceHost
Publisher         : CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 10.0.26200.8655
PackageFamilyName : Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy
SignatureKind     : System

Name              : MicrosoftWindows.Client.CBS
Publisher         : CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 1000.26200.8655.0
PackageFamilyName : MicrosoftWindows.Client.CBS_cw5n1h2txyewy
SignatureKind     : System

Name              : Microsoft.LockApp
Publisher         : CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 10.0.26200.8655
PackageFamilyName : Microsoft.LockApp_cw5n1h2txyewy
SignatureKind     : System

Name              : windows.immersivecontrolpanel
Publisher         : CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 10.0.8.1000
PackageFamilyName : windows.immersivecontrolpanel_cw5n1h2txyewy
SignatureKind     : System

Name              : Microsoft.SecHealthUI
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 1000.27840.0.1000
PackageFamilyName : Microsoft.SecHealthUI_8wekyb3d8bbwe
SignatureKind     : Store

Name              : Microsoft.WindowsNotepad
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 11.2605.12.0
PackageFamilyName : Microsoft.WindowsNotepad_8wekyb3d8bbwe
SignatureKind     : Store

Name              : Microsoft.WindowsCalculator
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 11.2603.4.0
PackageFamilyName : Microsoft.WindowsCalculator_8wekyb3d8bbwe
SignatureKind     : Store

Name              : Microsoft.ScreenSketch
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 11.2605.22.0
PackageFamilyName : Microsoft.ScreenSketch_8wekyb3d8bbwe
SignatureKind     : Store

Name              : Microsoft.Windows.Photos
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 2026.11050.2004.0
PackageFamilyName : Microsoft.Windows.Photos_8wekyb3d8bbwe
SignatureKind     : Store

Name              : Microsoft.WindowsTerminal
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 1.24.10212.0
PackageFamilyName : Microsoft.WindowsTerminal_8wekyb3d8bbwe
SignatureKind     : Store

Name              : MSTeams
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 26149.1205.4021.8331
PackageFamilyName : MSTeams_8wekyb3d8bbwe
SignatureKind     : Store

Name              : Microsoft.DesktopAppInstaller
Publisher         : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US
Version           : 1.28.140.0
PackageFamilyName : Microsoft.DesktopAppInstaller_8wekyb3d8bbwe
SignatureKind     : Store

Name              : BrightlineGraphics.HalyardRelayShell
Publisher         : CN=Brightline Graphics AB, O=Brightline Graphics AB, L=Gothenburg, C=SE
Version           : 26.2.1.0
PackageFamilyName : BrightlineGraphics.HalyardRelayShell_q3m8tz0k5v2ay
SignatureKind     : Developer

Name              : TuneBarn.TuneBarnMusic
Publisher         : CN=7C1E0B52-9D3F-4C0A-8E61-2B6D50F7A913
Version           : 4.8.212.0
PackageFamilyName : TuneBarn.TuneBarnMusic_r7n2d4xk9c1fg
SignatureKind     : Store
```

## sctd-directory-export\_2026-08-17.csv

[Open the file](inputs/sctd-directory-export_2026-08-17.csv) · CSV table, 2 KB

| Name | SamAccountName | ObjectClass | SID | Title | Workstation | Enabled | Created | Description |
|---|---|---|---|---|---|---|---|---|
| Administrator | Administrator | user | S-1-5-21-2718840955-1130422761-3904417286-500 |   |   | False | 2019-02-04 | Built-in account |
| Guest | Guest | user | S-1-5-21-2718840955-1130422761-3904417286-501 |   |   | False | 2019-02-04 | Built-in account |
| Carl Sanders | csanders | user | S-1-5-21-2718840955-1130422761-3904417286-1104 | President | SCTD-WS01 | True | 2019-02-04 |   |
| Maxine Hicks | mhicks | user | S-1-5-21-2718840955-1130422761-3904417286-1105 | Operations &amp; Compliance Manager | SCTD-WS02 | True | 2019-02-04 |   |
| Alice Fox | afox | user | S-1-5-21-2718840955-1130422761-3904417286-1108 | Lead Technical Writer | SCTD-WS03 | True | 2019-06-17 |   |
| Lucas Rose | lrose | user | S-1-5-21-2718840955-1130422761-3904417286-1109 | IT Support (part time) | SCTD-WS04 | True | 2020-01-13 | Member of local Administrators on all workstations |
| Carlos Vandenberg | cvandenberg | user | S-1-5-21-2718840955-1130422761-3904417286-1112 | Senior Illustrator | SCTD-WS05 | True | 2020-08-03 |   |
| Emily Harris | eharris | user | S-1-5-21-2718840955-1130422761-3904417286-1113 | Illustrator | SCTD-WS06 | True | 2021-05-10 |   |
| Diana Nguyen | dnguyen | user | S-1-5-21-2718840955-1130422761-3904417286-1117 | QA / Validation Lead | SCTD-WS07 | True | 2022-09-19 |   |
| Austin Harrison | aharrison | user | S-1-5-21-2718840955-1130422761-3904417286-1119 | Contract Illustrator |   | False | 2026-03-30 | Contract ended 7/31/2026. Disabled 8/3 LR |
| Adaeze Young | ayoung | user | S-1-5-21-2718840955-1130422761-3904417286-1123 | Technical Writer | SCTD-WS08 | True | 2026-08-17 | Starts 8/24/2026. WS08 rebuilt for her |
| svc-arklow | svc-arklow | user | S-1-5-21-2718840955-1130422761-3904417286-1106 |   |   | True | 2019-02-11 | Backup service account, SCTD-FS01 |
| AppCtl-Authoring | AppCtl-Authoring | group | S-1-5-21-2718840955-1130422761-3904417286-1201 |   |   |   | 2026-01-12 | Writers |
| AppCtl-Illustration | AppCtl-Illustration | group | S-1-5-21-2718840955-1130422761-3904417286-1202 |   |   |   | 2026-01-12 | Illustrators |
| AppCtl-QA | AppCtl-QA | group | S-1-5-21-2718840955-1130422761-3904417286-1203 |   |   |   | 2026-01-12 | QA and validation |
| AppCtl-IT | AppCtl-IT | group | S-1-5-21-2718840955-1130422761-3904417286-1204 |   |   |   | 2026-01-12 | IT support |
| AppCtl-Contractors | AppCtl-Contractors | group | S-1-5-21-2718840955-1130422761-3904417286-1205 |   |   |   | 2026-01-12 | Contract staff, in addition to their working group |
| Domain Users | Domain Users | group | S-1-5-21-2718840955-1130422761-3904417286-513 |   |   |   | 2019-02-04 |   |
| Domain Admins | Domain Admins | group | S-1-5-21-2718840955-1130422761-3904417286-512 |   |   |   | 2019-02-04 |   |

## user-writable-folders\_WS03\_WS05.txt

[Open the file](inputs/user-writable-folders_WS03_WS05.txt) · text, 4 KB

```
Folders ordinary users can write to, Program Files / Windows / ProgramData / root of C:
Pulled 8/12/2026 LR. WS01, 02, 04, 06, 07 match WS03 apart from IsoPlate and BREXCheck. WS06 also has the plotter
driver, same folders as WS05.

######## SCTD-WS03  (run by LR from an admin prompt)  ########

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\Windows"
 W C:\Windows\Registration\CRMLog
RW C:\Windows\System32\Com\dmp
RW C:\Windows\System32\FxsTmp
 W C:\Windows\System32\Microsoft\Crypto\RSA\MachineKeys
RW C:\Windows\System32\spool\drivers\color
 W C:\Windows\System32\spool\PRINTERS
 W C:\Windows\System32\spool\SERVERS
RW C:\Windows\SysWOW64\Com\dmp
RW C:\Windows\SysWOW64\FxsTmp
RW C:\Windows\Temp
RW C:\Windows\tracing

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "NT AUTHORITY\Authenticated Users" "C:\Windows"
RW C:\Windows\System32\Tasks
RW C:\Windows\SysWOW64\Tasks
RW C:\Windows\Tasks

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "Everyone" "C:\Windows"
No matching objects found.

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\Program Files"
RW C:\Program Files\Brightline\IsoPlate 9\Palettes

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "Everyone" "C:\Program Files"
No matching objects found.

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\Program Files (x86)"
RW C:\Program Files (x86)\Corvane\TechPub Studio\userext
RW C:\Program Files (x86)\Corvane\TechPub Studio\userext\cache

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "Everyone" "C:\Program Files (x86)"
No matching objects found.

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\ProgramData"
RW C:\ProgramData\Arklow\Agent\queue
RW C:\ProgramData\Lindqvist
RW C:\ProgramData\Lindqvist\BREXCheck

C:\Tools> accesschk64 -nobanner -w -q -u -d "NT AUTHORITY\Authenticated Users" C:\*
RW C:\Temp
RW C:\Tools
RW C:\Validation

######## SCTD-WS05  (run by LR from an admin prompt)  ########

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\Windows"
 W C:\Windows\Registration\CRMLog
RW C:\Windows\System32\Com\dmp
RW C:\Windows\System32\FxsTmp
 W C:\Windows\System32\Microsoft\Crypto\RSA\MachineKeys
RW C:\Windows\System32\spool\drivers\color
 W C:\Windows\System32\spool\PRINTERS
 W C:\Windows\System32\spool\SERVERS
RW C:\Windows\SysWOW64\Com\dmp
RW C:\Windows\SysWOW64\FxsTmp
RW C:\Windows\Temp
RW C:\Windows\tracing

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "NT AUTHORITY\Authenticated Users" "C:\Windows"
RW C:\Windows\System32\Tasks
RW C:\Windows\SysWOW64\Tasks
RW C:\Windows\Tasks

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "Everyone" "C:\Windows"
RW C:\Windows\PlotDrv
RW C:\Windows\PlotDrv\spool

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\Program Files"
RW C:\Program Files\Brightline\Halyard Plate 2026\Symbols
RW C:\Program Files\Brightline\Halyard Plate 2026\Symbols\Shared
RW C:\Program Files\Brightline\IsoPlate 9\Palettes

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "Everyone" "C:\Program Files"
No matching objects found.

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\Program Files (x86)"
RW C:\Program Files (x86)\Corvane\TechPub Studio\userext
RW C:\Program Files (x86)\Corvane\TechPub Studio\userext\cache

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "Everyone" "C:\Program Files (x86)"
RW C:\Program Files (x86)\Common Files\Kestrel\Licensing\logs

C:\Tools> accesschk64 -nobanner -w -s -q -u -d "BUILTIN\Users" "C:\ProgramData"
RW C:\ProgramData\Arklow\Agent\queue

C:\Tools> accesschk64 -nobanner -w -q -u -d "NT AUTHORITY\Authenticated Users" C:\*
RW C:\Plates
RW C:\Temp
RW C:\Tools
RW C:\Validation

```
