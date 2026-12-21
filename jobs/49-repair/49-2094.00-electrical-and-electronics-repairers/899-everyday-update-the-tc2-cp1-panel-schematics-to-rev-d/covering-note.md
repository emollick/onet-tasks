Beverly,

The five Rev D sheets and the 11 x 17 plot are ready for your check. Every redline and everything on the work order that affects the drawings is in. I compared each sheet against Rev C to confirm nothing else changed. Rev D is dated 02/12/2026, BY is JOR, and CHK and APP are blank.

**What changed**
- **E01:** VFD3 replaces M3, drawn like VFD4, with the shielded cable note at TC2-03.
- **E02:**
  - CB6 is 6 A and PS1 is the 10 A unit.
  - The M3 aux is out of the reset loop, so 2133 runs to SR1 S34.
  - VFD3 S1 and S2 are on lines 216 and 218.
- **E03:** IN 6 is VFD3 ready and IN 14 is PE-05. PB2 is on TB2-28 and 29.
- **E04:**
  - OUT 2 runs VFD3, and BN1 is on OUT 9 with wire 4121.
  - OUT 6 reads BAD POINT - DO NOT USE.
  - The VFD3 settings column is added.
- **E05:** The bill of material, TB1 and TB2 match the above. TB2-13 and 14 are now SPARE.
- **Cross-references:** VFD3 lists 216, 218, 309 and 405. Its run and ready points refer back to 113. All M3 references are gone, and the rest of the set checked out.

**Please check**
1. **VFD3 settings.** I entered them as written on the work order, but they don't match VFD4. The preset is 52.0 Hz against 45.0, motor RPM is 1740 against 1725, and the ramps are shorter. Operations asked for the two conveyors to be matched, so please confirm with Caleb that this is intended.
2. **PB2 terminals.** I show 2081 on TB2-28 and 3201 on TB2-29, following the redline. The work order doesn't say which wire is on which terminal.
3. **Lines 216 and 218.** I added "WIRED FROM VFD4 S1" and "S2", because the work order says that is where the jumpers start.
4. **VFD cable.** I left it off the bill of material because VFD4's cable isn't listed either.

**Night crew:** Pull the Rev C plot from the door so nobody lands the beacon back on OUT 6. Wire 4121 goes on OUT 9. Once the module is changed under WO 26-02240, OUT 6 will need another revision to read SPARE.

The DXFs call for Arial. The plot uses a matching substitute font because Arial wasn't available here. I haven't opened the DXFs in AutoCAD.

Files are in output/:
- BHS-TC2-E01_RevD.dxf
- BHS-TC2-E02_RevD.dxf
- BHS-TC2-E03_RevD.dxf
- BHS-TC2-E04_RevD.dxf
- BHS-TC2-E05_RevD.dxf
- BHS-TC2-CP1_RevD.pdf
