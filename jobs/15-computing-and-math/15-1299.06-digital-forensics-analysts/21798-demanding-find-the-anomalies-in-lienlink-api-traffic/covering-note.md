Emma, yes, data is walking out, by three routes. Two were still running when the files end on Sunday night.

**Act on these today (top three rows of the register)**
1. **Document server app-23 is uploading to a rented outside server, 203.0.113.142.**
   - It has sent about 7.9 GB since 9:17 pm on 7 Aug. The upload is encrypted, so I can't say what is in it.
   - Don't reboot the server. Start a memory capture, then cut the connection within the hour, whether or not the capture has finished.
   - Removing firewall rule line 7 won't stop a session that is already open. Clear the live session too.
2. **Someone is pulling title records in number order with three dealer keys: CL-0417, CL-0602 and CL-0733.**
   - Each key is shared across many stores. Block the pattern at lb-01 first (the register has the filter), then replace the keys.
3. **Test key CL-9001 took the 12 Aug lien file at 2:51 am on 14 Aug.**
   - The request came from an address that wasn't on the security test ticket. Revoke the key now.
   - Ask Ironweed whether 198.51.100.77 is theirs. I can't tell from traffic.

**Cleared**
- **4.3 GB download:** it never happened. About 14 KB actually crossed, and the size was a logging error. The address is still bad, because it is one of those pulling titles in item 2.
- **Connection jump:** this isn't Tuan's change. It began two days earlier, when lenders started moving to a new SDK that opens one connection per request.
- **Switch against sensor:** the switch counter rolls over during backups. Once that and the sensor's own errors are corrected, 8.2 GB is left over, and nearly all of it is the app-23 upload.

**For Janice**
- **Count:** 3,331 titles is a floor. The sensor lost about half its traffic for nine hours on 12 Aug, so the true figure is probably about 3,550, and at most 3,621 through 16 Aug.
- **Titles to check:** I added a sheet with the 290 title numbers that fall in that gap. The application logs can settle each one.
- **Not counted:** the titles in the lien file, and whatever left app-23. She needs the 12 Aug batch file itself to list the first group.

**Baseline:** the week of the 3rd wasn't clean, because items 1 and 2 both began during it. For those two I used Monday the 3rd as normal.

Files are in output/:
- lienlink_anomalies.xlsx
- lienlink_chart.pdf
