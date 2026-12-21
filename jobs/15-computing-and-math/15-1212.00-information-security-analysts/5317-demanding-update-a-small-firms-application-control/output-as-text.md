# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## appctl-groups.csv

[Open the file](output/appctl-groups.csv) · CSV table, 1 KB

| Group | Member | Added | Ticket | Note |
|---|---|---|---|---|
| AppCtl-Authoring | afox | 2026-01-12 | CHG-0045 |   |
| AppCtl-Authoring | ayoung | 2026-08-30 | Policy v1.8 | Writer. Started 8/24 |
| AppCtl-Illustration | cvandenberg | 2026-01-12 | CHG-0045 |   |
| AppCtl-Illustration | eharris | 2026-01-12 | CHG-0045 | Exception to 9/30/2026 for WP 0042 0043 0044 (M. Hicks 8/13). Take out 9/30 |
| AppCtl-QA | dnguyen | 2026-01-12 | CHG-0045 |   |
| AppCtl-QA | eharris | 2026-08-30 | Policy v1.8 | Moves to QA 8/31 (M. Hicks 8/13) |
| AppCtl-IT | lrose | 2026-01-12 | CHG-0045 |   |

## SCTD-AppControl-Workstations\_v1.8-WATCHING-fallback.xml

[Open the file](output/SCTD-AppControl-Workstations_v1.8-WATCHING-fallback.xml) · XML, 30 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<AppLockerPolicy Version="1">
  <RuleCollection Type="Appx" EnforcementMode="AuditOnly">
    <FilePublisherRule Id="e637b05a-3037-597b-b3df-953fea9e2032" Name="Start menu" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.Windows.StartMenuExperienceHost" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="2753110e-95b0-5afe-b84b-609d7f6fc337" Name="Windows taskbar and notifications" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.Windows.ShellExperienceHost" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="d2dc94fd-1cb5-520f-9c22-2bf3f74205b7" Name="Windows shell features" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="MicrosoftWindows.Client.CBS" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="90a92a71-6f68-56d4-9fbc-69afc870ec92" Name="Windows lock screen" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.LockApp" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="b4ed0a1a-739c-54f7-8302-ea283f48232c" Name="Settings" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="windows.immersivecontrolpanel" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="c0639069-7959-5cb6-826d-639eb65a0cbd" Name="Windows Security" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.SecHealthUI" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="22a00925-813a-5ff7-b4d8-b6842d325a2b" Name="Notepad" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.WindowsNotepad" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="de2e6dd9-3de4-5ecc-9caa-cb660f9a202d" Name="Calculator" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.WindowsCalculator" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="4cb1b152-5a2d-50e4-8d57-62e8a63e4452" Name="Snipping Tool" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.ScreenSketch" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="138c48cd-fcfc-589e-b103-a282fbddb4f8" Name="Photos" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.Windows.Photos" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="e85db581-be93-5ebc-ac89-97f21def283b" Name="Terminal" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.WindowsTerminal" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="465ee0ff-dab8-51e7-abaf-69953829d8ed" Name="Windows App Installer" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.DesktopAppInstaller" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="8e9ecd74-cab1-51e8-ba05-c2967fc61928" Name="Microsoft Teams" Description="Meetings the customer hosts. CHG-0059" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="MSTeams" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
  </RuleCollection>
  <RuleCollection Type="Exe" EnforcementMode="AuditOnly">
    <FilePathRule Id="921cc481-6e17-4653-8f75-050b80acca20" Name="(Default Rule) All files located in the Program Files folder" Description="Everyone runs what IT has put in Program Files. Left out: the Brightline folder and programs the register limits to a group (each has its own rule), and folders staff can write to. CHG-0043, SR-2026-014" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%PROGRAMFILES%\*"/>
      </Conditions>
      <Exceptions>
        <FilePublisherCondition PublisherName="O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US" ProductName="ARKLOW RESTORE CONSOLE" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="VISUAL STUDIO CODE" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS PROCESS EXPLORER" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS PROCMON" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS AUTORUNS" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS TCPVIEW" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePathCondition Path="%PROGRAMFILES%\Brightline\*"/>
        <FilePathCondition Path="%PROGRAMFILES%\Corvane\TechPub Studio\userext\*"/>
        <FilePathCondition Path="%PROGRAMFILES%\Common Files\Kestrel\Licensing\logs\*"/>
      </Exceptions>
    </FilePathRule>
    <FilePathRule Id="a61c8b2c-a319-4cd0-9690-d2177cad7b51" Name="(Default Rule) All files located in the Windows folder" Description="Everyone runs what is in the Windows folder. Left out: the folders inside it that staff can write to, from the WS03 and WS05 list of 8/12/2026. CHG-0043, CHG-0048" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%WINDIR%\*"/>
      </Conditions>
      <Exceptions>
        <FilePathCondition Path="%WINDIR%\Temp\*"/>
        <FilePathCondition Path="%WINDIR%\Tasks\*"/>
        <FilePathCondition Path="%WINDIR%\tracing\*"/>
        <FilePathCondition Path="%WINDIR%\Registration\CRMLog\*"/>
        <FilePathCondition Path="%WINDIR%\PlotDrv\*"/>
        <FilePathCondition Path="%SYSTEM32%\Com\dmp\*"/>
        <FilePathCondition Path="%SYSTEM32%\FxsTmp\*"/>
        <FilePathCondition Path="%SYSTEM32%\Tasks\*"/>
        <FilePathCondition Path="%SYSTEM32%\Microsoft\Crypto\RSA\MachineKeys\*"/>
        <FilePathCondition Path="%SYSTEM32%\spool\drivers\color\*"/>
        <FilePathCondition Path="%SYSTEM32%\spool\PRINTERS\*"/>
        <FilePathCondition Path="%SYSTEM32%\spool\SERVERS\*"/>
        <FilePathCondition Path="%WINDIR%\SysWOW64\Com\dmp\*"/>
        <FilePathCondition Path="%WINDIR%\SysWOW64\FxsTmp\*"/>
        <FilePathCondition Path="%WINDIR%\SysWOW64\Tasks\*"/>
      </Exceptions>
    </FilePathRule>
    <FilePathRule Id="fd686d83-a829-4351-8ff4-27c7de5755d2" Name="(Default Rule) All files" Description="Allows members of the local Administrators group to run all applications. Only works from an admin prompt. CHG-0043" UserOrGroupSid="S-1-5-32-544" Action="Allow">
      <Conditions>
        <FilePathCondition Path="*"/>
      </Conditions>

… (the rest is in the original file)
```

## SCTD-AppControl-Workstations\_v1.8.xml

[Open the file](output/SCTD-AppControl-Workstations_v1.8.xml) · XML, 30 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<AppLockerPolicy Version="1">
  <RuleCollection Type="Appx" EnforcementMode="Enabled">
    <FilePublisherRule Id="e637b05a-3037-597b-b3df-953fea9e2032" Name="Start menu" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.Windows.StartMenuExperienceHost" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="2753110e-95b0-5afe-b84b-609d7f6fc337" Name="Windows taskbar and notifications" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.Windows.ShellExperienceHost" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="d2dc94fd-1cb5-520f-9c22-2bf3f74205b7" Name="Windows shell features" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="MicrosoftWindows.Client.CBS" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="90a92a71-6f68-56d4-9fbc-69afc870ec92" Name="Windows lock screen" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.LockApp" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="b4ed0a1a-739c-54f7-8302-ea283f48232c" Name="Settings" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Windows, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="windows.immersivecontrolpanel" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="c0639069-7959-5cb6-826d-639eb65a0cbd" Name="Windows Security" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.SecHealthUI" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="22a00925-813a-5ff7-b4d8-b6842d325a2b" Name="Notepad" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.WindowsNotepad" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="de2e6dd9-3de4-5ecc-9caa-cb660f9a202d" Name="Calculator" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.WindowsCalculator" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="4cb1b152-5a2d-50e4-8d57-62e8a63e4452" Name="Snipping Tool" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.ScreenSketch" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="138c48cd-fcfc-589e-b103-a282fbddb4f8" Name="Photos" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.Windows.Photos" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="e85db581-be93-5ebc-ac89-97f21def283b" Name="Terminal" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.WindowsTerminal" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="465ee0ff-dab8-51e7-abaf-69953829d8ed" Name="Windows App Installer" Description="Comes with Windows. Windows apps need their own rule once programs are blocking. CHG-0043" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="Microsoft.DesktopAppInstaller" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
    <FilePublisherRule Id="8e9ecd74-cab1-51e8-ba05-c2967fc61928" Name="Microsoft Teams" Description="Meetings the customer hosts. CHG-0059" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePublisherCondition PublisherName="CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US" ProductName="MSTeams" BinaryName="*">
          <BinaryVersionRange LowSection="0.0.0.0" HighSection="*"/>
        </FilePublisherCondition>
      </Conditions>
    </FilePublisherRule>
  </RuleCollection>
  <RuleCollection Type="Exe" EnforcementMode="Enabled">
    <FilePathRule Id="921cc481-6e17-4653-8f75-050b80acca20" Name="(Default Rule) All files located in the Program Files folder" Description="Everyone runs what IT has put in Program Files. Left out: the Brightline folder and programs the register limits to a group (each has its own rule), and folders staff can write to. CHG-0043, SR-2026-014" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%PROGRAMFILES%\*"/>
      </Conditions>
      <Exceptions>
        <FilePublisherCondition PublisherName="O=BRIGHTLINE GRAPHICS AB, L=GOTHENBURG, C=SE" ProductName="*" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=ARKLOW DATA INC., L=DUBLIN, S=OHIO, C=US" ProductName="ARKLOW RESTORE CONSOLE" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="VISUAL STUDIO CODE" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS PROCESS EXPLORER" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS PROCMON" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS AUTORUNS" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePublisherCondition PublisherName="O=MICROSOFT CORPORATION, L=REDMOND, S=WASHINGTON, C=US" ProductName="SYSINTERNALS TCPVIEW" BinaryName="*">
          <BinaryVersionRange LowSection="*" HighSection="*"/>
        </FilePublisherCondition>
        <FilePathCondition Path="%PROGRAMFILES%\Brightline\*"/>
        <FilePathCondition Path="%PROGRAMFILES%\Corvane\TechPub Studio\userext\*"/>
        <FilePathCondition Path="%PROGRAMFILES%\Common Files\Kestrel\Licensing\logs\*"/>
      </Exceptions>
    </FilePathRule>
    <FilePathRule Id="a61c8b2c-a319-4cd0-9690-d2177cad7b51" Name="(Default Rule) All files located in the Windows folder" Description="Everyone runs what is in the Windows folder. Left out: the folders inside it that staff can write to, from the WS03 and WS05 list of 8/12/2026. CHG-0043, CHG-0048" UserOrGroupSid="S-1-1-0" Action="Allow">
      <Conditions>
        <FilePathCondition Path="%WINDIR%\*"/>
      </Conditions>
      <Exceptions>
        <FilePathCondition Path="%WINDIR%\Temp\*"/>
        <FilePathCondition Path="%WINDIR%\Tasks\*"/>
        <FilePathCondition Path="%WINDIR%\tracing\*"/>
        <FilePathCondition Path="%WINDIR%\Registration\CRMLog\*"/>
        <FilePathCondition Path="%WINDIR%\PlotDrv\*"/>
        <FilePathCondition Path="%SYSTEM32%\Com\dmp\*"/>
        <FilePathCondition Path="%SYSTEM32%\FxsTmp\*"/>
        <FilePathCondition Path="%SYSTEM32%\Tasks\*"/>
        <FilePathCondition Path="%SYSTEM32%\Microsoft\Crypto\RSA\MachineKeys\*"/>
        <FilePathCondition Path="%SYSTEM32%\spool\drivers\color\*"/>
        <FilePathCondition Path="%SYSTEM32%\spool\PRINTERS\*"/>
        <FilePathCondition Path="%SYSTEM32%\spool\SERVERS\*"/>
        <FilePathCondition Path="%WINDIR%\SysWOW64\Com\dmp\*"/>
        <FilePathCondition Path="%WINDIR%\SysWOW64\FxsTmp\*"/>
        <FilePathCondition Path="%WINDIR%\SysWOW64\Tasks\*"/>
      </Exceptions>
    </FilePathRule>
    <FilePathRule Id="fd686d83-a829-4351-8ff4-27c7de5755d2" Name="(Default Rule) All files" Description="Allows members of the local Administrators group to run all applications. Only works from an admin prompt. CHG-0043" UserOrGroupSid="S-1-5-32-544" Action="Allow">
      <Conditions>
        <FilePathCondition Path="*"/>
      </Conditions>
    </FilePathRule>

… (the rest is in the original file)
```

## SCTD-AppControl\_v1.8\_Change-Record.docx

[Open the file](output/SCTD-AppControl_v1.8_Change-Record.docx) · Word document, 41 KB

Salado Creek Technical Data, LLC. Replaces version 1.7 on SCTD-WS01 to WS08. Lucas loads it Sunday evening, August 30, 2026. Change no.: \_\_\_\_\_\_\_\_\_\_\_\_ Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Act on this today: WS02 looks compromised

[TABLE]

#### 2. What happens when it loads

Programs go from watching to blocking on all eight PCs **as soon as the policy loads on Sunday**, not on Monday morning. Installers stay blocking. Scripts watch only. The three-week log was run through the new rules: 32 person-and-program lines are stopped, all listed in stopped-on-aug-31.csv. Most are IsoPlate, old BREXCheck and OneDrive. Once the weekend installs are done, nothing a person is approved for is stopped, apart from one old copy of Perch. **Carl, two are yours:** that old Perch is on WS01. It is version 5.12, which a meeting invite can take over, so it needs updating now. DeskHop is a refused remote access program.

#### 3. What changed and why

| **Change**                                                                                                                                     | **Why**                                                                                                                                                                      | **Item** |
|------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| Program rules set to blocking. A Windows apps part added, also blocking, with 13 rules.                                                        | Once programs are blocking, Windows stops every Windows app that has no rule: Start menu, Settings, Teams. The meeting did not cover this.                                   |          |
| Scripts set to watching.                                                                                                                       | Since the July 20 rebuild this part has read “NotConfigured”. With rules in it, Windows treats that as blocking, which broke valpack.ps1.                                    | OI-30    |
| Perch rule turned the right way round.                                                                                                         | It allowed 5.16.2 and older and flagged newer. That is why only Carl and Maxine were clear.                                                                                  | OI-29    |
| TransitLock allowed under its new company name. Contractors blocked under both names.                                                          | Version 8.1 is signed by Meridian. WS01 and WS02 still need the old name.                                                                                                    | OI-35    |
| The block on all Brightline programs for QA is out. Halyard Plate is limited to illustrators, Halyard View to writers, illustrators and QA.    | That block would have stopped the viewer for QA, and Emily’s three work packages. Alice was caught because she was still in the QA group. Diana still cannot run the editor. | OI-32    |
| PlateSplit given to the Illustration group.                                                                                                    | The rule named Austin only.                                                                                                                                                  | OI-33    |
| Four Sysinternals tools allowed for IT by publisher. The C:\Tools folder rule is out.                                                          | That rule used a folder name AppLocker does not recognize, and staff can write to C:\Tools. The admin rule only works from an admin prompt.                                  | OI-31    |
| Halyard Plate, its licence client and converter, and BREXCheck 5.4.0 in. Relay blocked for everyone. IsoPlate, BREXCheck 5.2.0 and cgmfix out. | SR-2026-014 and SR-2026-015. The macro console and bxupdate have no rule, so they do not run.                                                                                |          |
| VS Code allowed for QA. Arklow Restore Console limited to IT.                                                                                  | VS Code was approved but never had a rule. Anyone could run the console.                                                                                                     |          |
| Folders staff can write to are left out of the Program Files and Windows rules.                                                                | Standard 3.3. The plotter monitor and pubmerge run from such folders, so each has its own rule.                                                                              |          |
| Groups: Adaeze into Authoring, Emily into QA. Austin out of both groups, Alice out of QA.                                                      | Austin’s contract ended July 31. Alice’s cover ended May 22.                                                                                                                 |          |

#### 4. Before Sunday evening

| **When**            | **What**                                                                                                                                                                                                                                                                                                                                             | **Who**                |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Now                 | Section 1. Update Perch on WS01. Block Halyard Relay’s internet access on WS05 (section 7).                                                                                                                                                                                                                                                          | Lucas                  |
| Thu 27 (advised)    | Load the new group file and the WATCHING copy of 1.8. It blocks no programs, fixes valpack early, and Friday’s log shows anything the last one missed, including Windows apps.                                                                                                                                                                       | Maxine to agree, Lucas |
| By Fri 28           | Install VS Code in Emily’s profile on WS06, and set up valpack and C:\Validation there. Profile installers will not run after Sunday. Ask Adaeze what she uses; she is not in the log.                                                                                                                                                               | Lucas, Diana           |
| By Fri 28           | Run the Windows apps list on the other seven PCs. It came from WS05 only, and any app not on it stops. Run the writable-folder check on WS08, which the list does not mention, and on C:\SCTD\bin.                                                                                                                                                   | Lucas                  |
| Weekend             | **BREXCheck:** repeat Get-FileHash on the staged files against the vendor sheet, because FS01 was reachable from WS02 after August 11. If they match, install on WS03, WS06, WS07 and WS08. Remove old copies and bxupdate.exe. The rule holds AppLocker’s own hash, which differs from the vendor’s number for the same file.                       | Lucas                  |
| Weekend             | **Halyard:** install on WS03, WS05, WS06, WS07 and WS08. Point TechPub Studio at HalyardView.exe. Remove the Halyard Relay Windows app, and TuneBarn Music from WS05. Uninstall IsoPlate everywhere.                                                                                                                                                 | Lucas                  |
| Sunday evening      | 1\. Save a copy of the running policy (before Thursday’s load, if you do that). 2. Load the group file; check that AppCtl-Contractors is empty and Alice is out of QA. 3. Import 1.8 as a **replacement, not a merge**. 4. Run gpupdate /force and restart all eight PCs, so the new groups take effect. 5. Check Start, Settings and Teams on each. | Lucas                  |
| Mon 31, first thing | Carlos: open a plate, export a CGM, save a symbol. Alice: open a graphic from Studio, run BREXCheck and pubmerge. Diana and Emily: run valpack to the end. Lucas watches for event 8004 (programs) and 8022 (Windows apps). Then close the six open items in section 3.                                                                              | All                    |

#### 5. What has an end date

- **September 30:** Emily’s illustration exception, for WP 0042, 0043 and 0044 only (approved by Maxine August 13). Diana checks those three. Lucas takes her AppCtl-Illustration line out of the group file that evening and she signs out. After that she is QA only. The policy does not change.

- **October:** when WS01 and WS02 move to TransitLock 8.1, take out the two old-name rules. Scripts are reviewed the same month.

- **Every new release:** BREXCheck (about monthly) and Halyard’s CGM converter (about quarterly) need new hashes in the policy **before** the update goes on. Without them BREXCheck will not start and CGM exports fail.

#### 6. Going back

**One person or one program stopped:** do not go back. Lucas checks the event, the rule is corrected, and the policy is loaded again. **Several people cannot work and it is not fixed within an hour:** Carl or Maxine decides. Lucas imports SCTD-AppControl-Workstations_v1.8-WATCHING-fallback.xml as a replacement and runs gpupdate /force on each PC. It is the same policy with programs and Windows apps watching, so everything starts again and is still logged. The group file stays. **Do not reload 1.7.** It blocks scripts. IsoPlate and old BREXCheck stay off either way. Set a new date the same day, because our contracts require that only approved programs run.

#### 7. Other things in the log

- **Halyard Relay (WS05).** The part that shares drawings through the vendor’s cloud started with all 16 editor sessions from August 10 to 14, and Relay itself was opened on August 11 at 9:05 AM, four days after Maxine refused it. Find out which drawings were open and whether any was CUI. If one was shared, treat it as an incident too.

- **DeskHop (WS01).** Started four times from Carl’s Downloads, last on August 13. Check whether anyone connected.

- **Perch Assist (WS05).** Started once, August 4 at 1:02 PM. Ask Carlos whether someone took control.

- **Arklow Restore Console (WS05).** Carlos opened it twice on August 6. It can restore any folder on the file server. Ask what he needed.

- **OneDrive and GrammarPal.** Both refused. OneDrive starts every morning for all seven staff; Alice used GrammarPal throughout. Check whether customer files or text went out.

- **The viewer.** The register gives Halyard View to writers, illustrators and QA. Carl, Maxine and Lucas could open the IsoPlate viewer but will not have this one. None of them used it in the log.

- **Limits of the rules.** An admin prompt still runs almost anything, so delete PsExec from C:\Tools. Any signed installer still runs for anyone; that was not changed, and is worth raising in October.

## stopped-on-aug-31.csv

[Open the file](output/stopped-on-aug-31.csv) · CSV table, 11 KB

| Name | Workstation | Program | Path in the log | Times in log | Last seen | Reason | What the person should do | What Lucas should do |
|---|---|---|---|---|---|---|---|---|
| Carl Sanders | SCTD-WS01 | Perch Meetings 5.12.0 | %OSDRIVE%\\USERS\\CSANDERS\\APPDATA\\LOCAL\\PERCH\\PERCH.EXE | 15 | 8/14/2026 | Older than 5.16.2, the minimum. A meeting invite can take over this version (CHG-0061). | Stay out of Perch meetings on WS01 until Lucas has updated it. Once updated, it runs as normal. | Update Perch on WS01 to 5.17.3 now. Do not leave it for the weekend. |
| Carl Sanders | SCTD-WS01 | DeskHop | %OSDRIVE%\\USERS\\CSANDERS\\DOWNLOADS\\DESKHOP.EXE | 4 | 8/13/2026 | Refused remote access program (CHG-0058). | Stop using it and tell Lucas what it was for and whether anyone connected to WS01. If you need to reach your PC from outside, ask Maxine for an approved way. | Check WS01 for saved DeskHop sessions or an installed copy, then delete it. |
| Carl Sanders | SCTD-WS01 | OneDrive | %OSDRIVE%\\USERS\\CSANDERS\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 12 | 8/14/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | Nothing for you to do. Keep working files on SCTD-FS01. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
| Maxine Hicks | SCTD-WS02 | INV\_08112.pdf.exe (posing as a PDF invoice) | %OSDRIVE%\\USERS\\MHICKS\\APPDATA\\LOCAL\\TEMP\\INV\_08112.PDF.EXE | 1 | 8/11/2026 | Not approved. Probably malware. Same file as the RuntimeBroker.exe line below. | ACT NOW, not on the 31st. Stop using WS02 and do not open or delete the file. See section 1 of the change record. | Take WS02 off the network now and leave it switched on. Do not sign in to it. |
| Maxine Hicks | SCTD-WS02 | RuntimeBroker.exe in the Public folder (using a Windows program name) | %OSDRIVE%\\USERS\\PUBLIC\\LIBRARIES\\RUNTIMEBROKER.EXE | 4 | 8/14/2026 | Not approved. Probably malware. Same file as INV\_08112.pdf.exe. It ran at 2:14 AM on 8/12, 8/13 and 8/14. | ACT NOW, not on the 31st. Stop using WS02. See section 1 of the change record. | Same as the line above. Blocking stops this program from starting but does not clean the PC. Rebuild WS02. |
| Maxine Hicks | SCTD-WS02 | Perch installer 5.17.3 | %OSDRIVE%\\USERS\\MHICKS\\DOWNLOADS\\PERCHINSTALLER.EXE | 1 | 8/3/2026 | Not on the register. IT puts programs and updates on. | Nothing. Your Perch (5.16.2) is the minimum version and keeps running. Ask Lucas when it needs an update. | Put Perch updates on for her. Delete the installer from Downloads, after the WS02 work is finished. |
| Maxine Hicks | SCTD-WS02 | OneDrive | %OSDRIVE%\\USERS\\MHICKS\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 15 | 8/14/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | Nothing for you to do. Keep working files on SCTD-FS01. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
| Alice Fox | SCTD-WS03 | BREXCheck, older version | %OSDRIVE%\\PROGRAMDATA\\LINDQVIST\\BREXCHECK\\BREXCHECK.EXE | 8 | 8/14/2026 | Only 5.4.0 is approved from 8/31 (SR-2026-015). The copy in the log is an older one and is replaced that weekend. | Nothing. Version 5.4.0 runs for you from the same place. | Remove the older copy and install 5.4.0 before Sunday evening. Delete bxupdate.exe. |
| Alice Fox | SCTD-WS03 | BREXCheck window, older version | %OSDRIVE%\\PROGRAMDATA\\LINDQVIST\\BREXCHECK\\BREXGUI.EXE | 8 | 8/14/2026 | Only 5.4.0 is approved from 8/31 (SR-2026-015). The copy in the log is an older one and is replaced that weekend. | Nothing. Version 5.4.0 runs for you from the same place. | Remove the older copy and install 5.4.0 before Sunday evening. Delete bxupdate.exe. |
| Alice Fox | SCTD-WS03 | GrammarPal | %OSDRIVE%\\USERS\\AFOX\\APPDATA\\LOCAL\\GRAMMARPAL\\GRAMMARPAL.EXE | 15 | 8/14/2026 | Refused (CHG-0068). It sends the text to the vendor. | Stop using it now and tell Maxine whether customer text was open while it ran. Use the spelling and grammar check in Word. | Uninstall it from WS03. |
| Alice Fox | SCTD-WS03 | TechPub Studio updater | %OSDRIVE%\\USERS\\AFOX\\APPDATA\\LOCAL\\TEMP\\TPSUPD\\TPSUPDATE.EXE | 2 | 8/13/2026 | Not on the register. Studio updates are put on by IT. | Close the update prompt if it appears. Studio itself keeps running. | Turn off the update check in Studio if there is a setting. Put Studio updates on yourself. |
| Alice Fox | SCTD-WS03 | IsoPlate viewer | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | 11 | 8/14/2026 | Retired 8/29 with the rest of IsoPlate. | Use Halyard View. TechPub Studio will open it for you. | Install Halyard on this PC and point TechPub Studio at HalyardView.exe before Sunday evening. |
| Alice Fox | SCTD-WS03 | OneDrive | %OSDRIVE%\\USERS\\AFOX\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 15 | 8/14/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | Nothing for you to do. Keep working files on SCTD-FS01. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
| Carlos Vandenberg | SCTD-WS05 | Perch Assist | %OSDRIVE%\\USERS\\CVANDENBERG\\APPDATA\\LOCAL\\PERCH\\PERCHASSIST.EXE | 1 | 8/4/2026 | Refused (CHG-0062). It lets the other side drive the PC. | Say no if a meeting asks for it. Tell Lucas what the 8/4 session was and whether anyone took control. | Remove it from WS05. |
| Carlos Vandenberg | SCTD-WS05 | Arklow Restore Console | %PROGRAMFILES%\\ARKLOW\\RESTORE CONSOLE\\ARKRESTORE.EXE | 2 | 8/6/2026 | For IT only (CHG-0046). It can restore any folder on the file server. | Ask Lucas when you need a file restored. Tell him what you restored on 8/6. | Check the Arklow history for 8/6 from 4:31 PM. The console stays on the PC with the agent, but only you can run it. |
| Carlos Vandenberg | SCTD-WS05 | Halyard Relay | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\RELAY\\HALYARDRELAY.EXE | 1 | 8/11/2026 | Refused (SR-2026-014). It shares the open drawing through the vendor cloud. | Do not open it. Tell Maxine which drawing was open on 8/11 at 9:05 AM and who it was shared with. | Block its internet access on WS05 now. It is not stopped until Sunday. |
| Carlos Vandenberg | SCTD-WS05 | Halyard Relay host | %PROGRAMFILES%\\BRIGHTLINE\\HALYARD PLATE 2026\\RELAY\\RELAYHOST.EXE | 16 | 8/14/2026 | Refused (SR-2026-014). It starts with the plate editor, so it has run with every Halyard session. | Nothing. The editor works normally without it. | Block its internet access on WS05 now. It is not stopped until Sunday. |
| Carlos Vandenberg | SCTD-WS05 | IsoPlate 9 batch | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOBATCH.EXE | 8 | 8/14/2026 | Retired 8/29. IsoPlate comes off every PC that weekend and has no rule in v1.8. | Use Halyard Batch. Move any saved batch jobs by Friday 8/28. | Uninstall IsoPlate on Saturday and check that its folder is gone. |
| Carlos Vandenberg | SCTD-WS05 | IsoPlate 9 | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOPLATE.EXE | 36 | 8/14/2026 | Retired 8/29. IsoPlate comes off every PC that weekend and has no rule in v1.8. | Use Halyard Plate. Finish or convert anything still open in IsoPlate by Friday 8/28. | Uninstall IsoPlate on Saturday and check that its folder is gone. |
| Carlos Vandenberg | SCTD-WS05 | IsoPlate viewer | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | 15 | 8/14/2026 | Retired 8/29 with the rest of IsoPlate. | Use Halyard View. | Uninstall IsoPlate. Point TechPub Studio at HalyardView.exe. |
| Carlos Vandenberg | SCTD-WS05 | OneDrive | %OSDRIVE%\\USERS\\CVANDENBERG\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 15 | 8/14/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | Nothing for you to do. Keep working files on SCTD-FS01. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
| Diana Nguyen | SCTD-WS07 | BREXCheck, older version | %OSDRIVE%\\PROGRAMDATA\\LINDQVIST\\BREXCHECK\\BREXCHECK.EXE | 29 | 8/14/2026 | Only 5.4.0 is approved from 8/31 (SR-2026-015). The copy in the log is an older one and is replaced that weekend. | Nothing. Version 5.4.0 runs for you from the same place. | Remove the older copy and install 5.4.0 before Sunday evening. Delete bxupdate.exe. |
| Diana Nguyen | SCTD-WS07 | BREXCheck window, older version | %OSDRIVE%\\PROGRAMDATA\\LINDQVIST\\BREXCHECK\\BREXGUI.EXE | 15 | 8/14/2026 | Only 5.4.0 is approved from 8/31 (SR-2026-015). The copy in the log is an older one and is replaced that weekend. | Nothing. Version 5.4.0 runs for you from the same place. | Remove the older copy and install 5.4.0 before Sunday evening. Delete bxupdate.exe. |
| Diana Nguyen | SCTD-WS07 | IsoPlate viewer | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | 11 | 8/13/2026 | Retired 8/29 with the rest of IsoPlate. | Use Halyard View. TechPub Studio will open it for you. | Install Halyard on this PC and point TechPub Studio at HalyardView.exe before Sunday evening. |
| Diana Nguyen | SCTD-WS07 | OneDrive | %OSDRIVE%\\USERS\\DNGUYEN\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 15 | 8/14/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | Nothing for you to do. Keep working files on SCTD-FS01. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
| Emily Harris | SCTD-WS06 | Process Explorer | %OSDRIVE%\\TOOLS\\PROCEXP64.EXE | 1 | 8/5/2026 | For IT only (CHG-0055). | Ask Lucas if you think something on the PC needs looking at. If it was Lucas at your desk, nothing to do. | At someone else's PC, run your tools from an admin prompt or under your own login. |
| Emily Harris | SCTD-WS06 | FlatPic | %OSDRIVE%\\USERS\\EHARRIS\\APPDATA\\LOCAL\\FLATPIC\\FLATPIC.EXE | 3 | 8/12/2026 | Not on the register. | Stop using it. If you need it, send Maxine a software request before Friday 8/28. Halyard Plate covers drawing work. | Uninstall it from WS06 unless Maxine approves a request. |
| Emily Harris | SCTD-WS06 | IsoPlate 9 batch | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOBATCH.EXE | 8 | 8/12/2026 | Retired 8/29. IsoPlate comes off every PC that weekend and has no rule in v1.8. | Use Halyard Batch until 9/30. | Uninstall IsoPlate on Saturday and check that its folder is gone. |
| Emily Harris | SCTD-WS06 | IsoPlate 9 | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOPLATE.EXE | 39 | 8/14/2026 | Retired 8/29. IsoPlate comes off every PC that weekend and has no rule in v1.8. | Draw WP 0042, 0043 and 0044 in Halyard Plate. It runs for you until 9/30. Finish or convert anything still open in IsoPlate by Friday 8/28. | Install Halyard Plate on WS06 before Sunday evening and check her licence. Uninstall IsoPlate. |
| Emily Harris | SCTD-WS06 | IsoPlate viewer | %PROGRAMFILES%\\BRIGHTLINE\\ISOPLATE 9\\ISOVIEW.EXE | 13 | 8/14/2026 | Retired 8/29 with the rest of IsoPlate. | Use Halyard View. TechPub Studio will open it for you. | Install Halyard on this PC and point TechPub Studio at HalyardView.exe before Sunday evening. |
| Emily Harris | SCTD-WS06 | OneDrive | %OSDRIVE%\\USERS\\EHARRIS\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 13 | 8/14/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | Nothing for you to do. Keep working files on SCTD-FS01. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
| Lucas Rose | SCTD-WS04 | OneDrive | %OSDRIVE%\\USERS\\LROSE\\APPDATA\\LOCAL\\MICROSOFT\\ONEDRIVE\\ONEDRIVE.EXE | 9 | 8/13/2026 | Refused (CHG-0051). It starts at sign-in on every PC. | See the next column. | Before Sunday, check whether this copy is signed in and has copied any customer files. Then uninstall it so it does not try to start each morning. |
