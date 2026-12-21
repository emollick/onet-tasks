Wanda,

The Post Road controls package is ready for Danielle and Noah's Friday review. It is two files, both marked Rev 0, issued for panel design. I left the prepared-by and checked-by lines blank for signatures.

**Working levels and float heights**

| Location | Working levels | Float height |
|---|---|---|
| T-201 | Batch 1.50 to 3.50 ft; wells hold at 5.75 ft | LSHH-201 at 6 ft 3 in above the tank floor |
| AS-301 sump | P-301 stops at 7.0 in, setpoint 9.5 in; transfer pumps hold at 12.0 in | LSHH-301 at 20 in above the sump floor |

- **T-201:** The worst case is 1.2 batch starts an hour. The float leaves 11.2 minutes to overflow. A 15-minute bag change does not stop the wells.
- **Sump:** When the blower stops, the trays drain and raise the sump 6.8 in. I kept the levels low so that a power bump does not trip the float and block the restart.

**I/O:** There are 67 points used and 25 spares on eight modules. FIT-102 is scaled 0-50 gpm, unlike the other two well meters.

**Departures from KEG-CS-410, for you to accept**
- If EF-901 fails to run, it alarms but keeps its run command.
- The discharge rate trip has no added delay, because the one-minute average already is one.
- The pH trip waits 120 s instead of 5 s.

**Questions**

For Noah:
1. Should the dialer call if both transfer pumps stay in OFF for more than 60 minutes? I built it as he asked, with no call. If they are forgotten after a bag change, the site could stay down until the next visit.
2. Is a daytime-only call right for a frozen well line? I made it priority 2 because the other wells keep running.

For Danielle:

3. Is a 5-minute blower run-on acceptable at 38 degF? Tamarack asks for 10, but the design basis wants the blower off to slow freezing.
4. What is P-301's shutoff head? Below about 92 ft it can never reach the 40 psig trip.

For Vernon:

5. Can JS-901 trip in 2 s or less? If it is slower, a power bump could latch motor failures.
6. Is the top of the LSHH-301 cage piped to the sump air space? If it is open to the room, the float will trip falsely.
7. Does the methane-calibrated gas detector need a correction for petroleum vapor?

None of these stops Beatriz from starting. The P-301 and H-401 loop tuning and P-301's 56 Hz top speed are calculated starting values to trim at start-up.

Files are in output/:
- 26-0417_Controls_Workbook_Rev0.xlsx
- 26-0417_Control_Narrative_Rev0.docx
