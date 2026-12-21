Tamika, all four files are ready for your Wednesday review. By January 31, 161 of the 163 machines that need Stonewarden will have it. The other two are the Dumas batching stations, set for Sunday, February 15.

**The install script has never been run.** I had no Windows machine here. Its first runs are Thursday morning, on Jordan's test server and then an IT bench PC. Nothing else starts until both work.

**Before you load the firewall file Wednesday,** create these five groups in the Stonewarden console, spelled exactly like this: Workstations, YardRelays, Servers, ScaleHouses, MillStations. A machine whose group is missing gets cut off from new incoming connections.

**Calls I made**
- **Kestrel extension:** order 25 for $105, the minimum. The two Dumas stations and Hereford's Windows 7 grain tester need it. The tester can't run Stonewarden at all. The spares cover anything that slips. Nadia needs the order by lunchtime on the 23rd, before we'll know how Friona's week went.
- **Servers:** both Hyper-V hosts, SQL01, APP01 and ACC01 go Saturday, January 17. It's the only Saturday before Melissa's freeze. If that night fails, the next chance is February 7.
- **Mills:** Friona goes first, on January 18. Leilani does Vega and then Hereford on the 25th, with 10 minutes to spare at Hereford. If she leaves Vega after 2:30, Hereford moves to February 1. Dakota does Dalhart on the 28th.
- **Your 25 limit:** the biggest day is 24, on the holiday, so Tuesday the 20th will be your busiest phone morning. Laptops are done in the daytime and aren't counted.
- **Jordan's slow test server:** Windows Defender and Stonewarden are both scanning it. The script takes Defender off the servers.
- **Old firewall rules:** I left out four that nothing uses, including an open remote-access rule on the payroll server.

**Questions**
1. Jordan: which computer at each yard runs the RMM site probe? If it's one of our PCs, it needs a firewall rule before Thursday night.
2. Jordan: does anyone open shared folders on a server other than FS01, or remote into servers from outside the IT network or VPN? The new rules would block both.
3. Jordan: can computer accounts read the install share on FS01? The script needs that Thursday.
4. Rebecca: is it all right to do the mill office PCs at Friona, Hereford and Dumas on January 15 and 16? I took "one mill first" to mean only batching stations and scale houses. Those PCs hand out the install files to their yards.

The note to Rebecca and Melissa is dated January 14 and assumes you agree with the $105.

Files are in output/:
- Stonewarden_Rollout_Plan.xlsx
- stonewarden_firewall_rules.csv
- Install-Stonewarden.ps1
- Note_to_Rebecca_and_Melissa.docx
